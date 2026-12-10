// Fixed local performance comparison. No network, traffic generator, adaptive
// input search, toggling sequence or external service is present.
// Reuse the original three implementations without modifying their source.
#define main original_frozen_poc_main
#include "../poc/poc.cpp"
#undef main

namespace bytepoc {
using poc::N;
constexpr std::size_t RECORD_BYTES = 8;
constexpr std::size_t RECORD_COUNT = 12500;
constexpr std::size_t INPUT_BYTES = RECORD_BYTES * RECORD_COUNT;
constexpr std::size_t WORDS = N / 64;
static_assert(INPUT_BYTES == 100000 && N % 64 == 0);
constexpr std::array<const char *, 4> METHODS{
    "EAGER_INDEXED", "DIRECT_FACTORED", "VERSION_LAZY", "BITSET_EAGER"};
constexpr std::array<const char *, 3> PROFILES{"READ", "CHANGE", "REPEAT_REVOKE"};

struct Work {
    poc::Counters update{}, query{};
    std::uint64_t decoded_records = 0;
    std::uint64_t decoded_bytes = 0;
    std::uint64_t update_calls = 0;
    std::uint64_t bitmap_word_evaluations = 0;
    std::uint64_t bitmap_group_or_operations = 0;
    std::uint64_t bitmap_word_writes = 0;
    std::uint64_t bitmap_changed_bits = 0;
    std::uint64_t bitmap_query_bit_tests = 0;
};

template <poc::Method M> class Original {
    poc::Engine<M> engine_;
public:
    explicit Original(const poc::Data &data) : engine_(data) {}
    void reset() { engine_.reset(); }
    template <bool Count> void revoke(Work &work) {
        engine_.template apply<Count>(poc::Event::Shared, work.update);
    }
    template <bool Count> poc::Result query(std::uint32_t id, Work &work) {
        return engine_.template query<Count>(id, work.query);
    }
    std::uint64_t capacity_bytes() const { return engine_.capacity_bytes(); }
};

// Every bitmap bit represents the original formula for one document. ACL and
// local flags are static in this extension. All eight group bitmaps are built
// once. A real membership change recomputes 1024 complete 64-bit words.
class Bitset {
    const poc::Data &data_;
    std::uint8_t membership_ = poc::INITIAL_MEMBERSHIP;
    std::array<std::array<std::uint64_t, WORDS>, 8> groups_{};
    std::array<std::uint64_t, WORDS> direct_{}, deny_{}, current_{}, initial_{};

    template <bool Count> void recompute(Work &work) {
        std::array<unsigned, 8> active{};
        unsigned count = 0;
        for (unsigned group = 0; group < 8; ++group) {
            if ((membership_ & (1U << group)) != 0) { active[count++] = group; }
        }
        for (std::size_t word = 0; word < WORDS; ++word) {
            std::uint64_t value = direct_[word];
            for (unsigned i = 0; i < count; ++i) { value |= groups_[active[i]][word]; }
            value &= ~deny_[word];
            if constexpr (Count) {
                ++work.bitmap_word_evaluations;
                work.bitmap_group_or_operations += count;
                work.bitmap_changed_bits += std::popcount(current_[word] ^ value);
            }
            if (current_[word] != value) {
                current_[word] = value;
                if constexpr (Count) { ++work.bitmap_word_writes; }
            }
        }
    }
public:
    explicit Bitset(const poc::Data &data) : data_(data) {
        for (std::uint32_t id = 0; id < N; ++id) {
            const auto &doc = data_.docs[id];
            const auto word = id / 64;
            const std::uint64_t bit = 1ULL << (id % 64);
            for (unsigned group = 0; group < 8; ++group) {
                if ((doc.acl & (1U << group)) != 0) { groups_[group][word] |= bit; }
            }
            if (doc.direct != 0) { direct_[word] |= bit; }
            if (doc.deny != 0) { deny_[word] |= bit; }
        }
        Work ignored;
        recompute<false>(ignored);
        initial_ = current_;
    }
    void reset() { membership_ = poc::INITIAL_MEMBERSHIP; current_ = initial_; }
    template <bool Count> void revoke(Work &work) {
        const auto next = static_cast<std::uint8_t>(membership_ & 0xfeU);
        if (next == membership_) { return; }
        membership_ = next;
        if constexpr (Count) { ++work.update.source_writes; }
        recompute<Count>(work);
    }
    template <bool Count> poc::Result query(std::uint32_t id, Work &work) {
        if constexpr (Count) { ++work.query.queries; ++work.bitmap_query_bit_tests; }
        const bool allowed = ((current_[id / 64] >> (id % 64)) & 1ULL) != 0;
        if (!allowed) {
            if constexpr (Count) { ++work.query.deny; }
            return {false, 0};
        }
        if constexpr (Count) { ++work.query.allow; work.query.payload_words += 8; }
        const auto &p = data_.docs[id].payload;
        return {true, p[0] ^ p[1] ^ p[2] ^ p[3] ^ p[4] ^ p[5] ^ p[6] ^ p[7]};
    }
    std::uint64_t capacity_bytes() const { return sizeof(*this); }
};

std::vector<std::uint8_t> read_exact(const fs::path &path, std::size_t length) {
    if (fs::file_size(path) != length) { throw std::runtime_error("unexpected size: " + path.string()); }
    std::ifstream in(path, std::ios::binary);
    if (!in) { throw std::runtime_error("cannot read " + path.string()); }
    std::vector<std::uint8_t> raw(length);
    in.read(reinterpret_cast<char *>(raw.data()), static_cast<std::streamsize>(length));
    if (!in) { throw std::runtime_error("short read: " + path.string()); }
    return raw;
}

std::uint32_t u32(const std::uint8_t *p) {
    return static_cast<std::uint32_t>(p[0]) |
        (static_cast<std::uint32_t>(p[1]) << 8U) |
        (static_cast<std::uint32_t>(p[2]) << 16U) |
        (static_cast<std::uint32_t>(p[3]) << 24U);
}

std::uint64_t u64(const std::uint8_t *p) {
    std::uint64_t value = 0;
    for (unsigned i = 0; i < 8; ++i) { value |= static_cast<std::uint64_t>(p[i]) << (8U * i); }
    return value;
}

void verify_source(const poc::Data &data, const fs::path &source) {
    const auto directory = source / "datasets" / data.id;
    const auto docs = read_exact(directory / "docs.bin", N * 67ULL);
    for (std::uint32_t id = 0; id < N; ++id) {
        const auto offset = static_cast<std::size_t>(id) * 67;
        const auto &doc = data.docs[id];
        if (docs[offset] != doc.acl || docs[offset + 1] != doc.direct || docs[offset + 2] != doc.deny) {
            throw std::runtime_error("source document facts differ from frozen generator");
        }
        for (unsigned w = 0; w < 8; ++w) {
            if (u64(docs.data() + offset + 3 + w * 8) != doc.payload[w]) {
                throw std::runtime_error("source payload differs from frozen generator");
            }
        }
    }
    const auto ids = read_exact(directory / "queries_qN.u32le", N * 4ULL);
    for (std::uint32_t i = 0; i < N; ++i) {
        if (u32(ids.data() + i * 4ULL) != data.qn[i]) {
            throw std::runtime_error("source query order differs from frozen generator");
        }
    }
}

using Bytes = std::array<std::uint8_t, INPUT_BYTES>;
Bytes make_trace(const poc::Data &data, unsigned profile) {
    Bytes bytes{};
    for (std::size_t i = 0; i < RECORD_COUNT; ++i) {
        const bool revoke = profile == 2 || (profile == 1 && i == 0);
        bytes[i * RECORD_BYTES] = revoke ? 2 : 1;
        const std::uint32_t argument = revoke ? 0 : data.qn[i];
        for (unsigned part = 0; part < 4; ++part) {
            bytes[i * RECORD_BYTES + 4 + part] = static_cast<std::uint8_t>(argument >> (part * 8));
        }
    }
    return bytes;
}

template <bool Count, class Engine>
std::size_t process(Engine &engine, const Bytes &input, std::vector<poc::Result> &results, Work &work) {
    std::size_t returned = 0;
    for (std::size_t offset = 0; offset < input.size(); offset += RECORD_BYTES) {
        const auto *record = input.data() + offset;
        const unsigned operation = record[0];
        const auto argument = u32(record + 4);
        if (record[1] != 0 || record[2] != 0 || record[3] != 0) {
            throw std::runtime_error("reserved bytes must be zero");
        }
        if constexpr (Count) { ++work.decoded_records; work.decoded_bytes += RECORD_BYTES; }
        if (operation == 1) {
            if (argument >= N) { throw std::runtime_error("document outside fixed model"); }
            results[returned++] = engine.template query<Count>(argument, work);
        } else if (operation == 2 && argument == 0) {
            if constexpr (Count) { ++work.update_calls; }
            engine.template revoke<Count>(work);
        } else { throw std::runtime_error("unsupported fixed command"); }
    }
    return returned;
}

std::size_t validate_answers(const poc::Data &data, unsigned profile,
                            const std::vector<poc::Result> &answers, std::size_t returned,
                            const poc::Reference &reference) {
    const std::size_t first = profile == 1 ? 1 : 0;
    const std::size_t expected = profile == 2 ? 0 : RECORD_COUNT - first;
    if (returned != expected) { throw std::runtime_error("incorrect answer count"); }
    for (std::size_t i = 0; i < expected; ++i) {
        const auto id = data.qn[first + i];
        if (answers[i].allowed != (reference.allowed[id] != 0) || answers[i].digest != reference.digest[id]) {
            throw std::runtime_error("answer mismatch at doc " + std::to_string(id));
        }
    }
    return expected;
}

template <class Engine>
std::uint64_t validate_full(Engine &engine, const poc::Reference &reference) {
    Work ignored;
    for (std::uint32_t id = 0; id < N; ++id) {
        const auto actual = engine.template query<false>(id, ignored);
        if (actual.allowed != (reference.allowed[id] != 0) || actual.digest != reference.digest[id]) {
            throw std::runtime_error("full final-state mismatch at doc " + std::to_string(id));
        }
    }
    return N;
}

struct Logs {
    std::ofstream measurements, counters, audit, construction, data_preparation;
    std::uint64_t rows = 0, measured = 0;
    explicit Logs(const fs::path &out)
        : measurements(poc::open_output(out / "measurements.csv")),
          counters(poc::open_output(out / "counters.csv")),
          audit(poc::open_output(out / "audit.csv")),
          construction(poc::open_output(out / "construction.csv")),
          data_preparation(poc::open_output(out / "data_preparation.csv")) {
        const std::string key = "dataset_id,K,seed,profile,phase,trial,method,method_position";
        measurements << key << ",input_bytes,records,queries,update_calls,reset_cpu_ns,reset_wall_ns,horizon_cpu_ns,horizon_wall_ns\n";
        counters << key << ",decoded_bytes,decoded_records,update_calls,source_writes,revision_writes,dependency_edges_visited,update_scalar_authorization_evaluations,query_scalar_authorization_evaluations,update_decision_value_writes,query_decision_value_writes,certificate_refreshes,certificate_checks,group_version_comparisons,queries,allow,deny,payload_words,bitmap_word_evaluations,bitmap_group_or_operations,bitmap_word_writes,bitmap_changed_bits,bitmap_query_bit_tests\n";
        audit << key << ",timed_query_checked,counted_query_checked,timed_full_state_checked,counted_full_state_checked,timed_mismatches,counted_mismatches,exported_answers\n";
        construction << "dataset_id,K,seed,method,construction_cpu_ns,construction_wall_ns,estimated_owned_capacity_bytes,initial_full_state_checked\n";
        data_preparation << "dataset_id,K,seed,reconstruction_and_source_verification_cpu_ns,reconstruction_and_source_verification_wall_ns,docs_source_bytes,query_source_bytes,shared_data_estimated_capacity_bytes\n";
    }
    void flush() { measurements.flush(); counters.flush(); audit.flush(); construction.flush(); data_preparation.flush(); }
};

std::string key(const poc::Data &data, unsigned profile, bool measured, unsigned trial,
                unsigned method, unsigned position) {
    return data.id + ',' + std::to_string(data.k) + ',' + std::to_string(data.seed) + ',' +
        PROFILES[profile] + ',' + (measured ? "measured" : "warmup") + ',' +
        std::to_string(trial) + ',' + METHODS[method] + ',' + std::to_string(position);
}

void export_answers(const fs::path &path, const std::vector<poc::Result> &answers, std::size_t count) {
    auto stream = poc::open_output(path, true);
    for (std::size_t i = 0; i < count; ++i) {
        stream.put(answers[i].allowed ? 1 : 0);
        poc::write_u64(stream, answers[i].digest);
    }
}

template <class Engine>
void trial(Engine &engine, const poc::Data &data, const Bytes &input, unsigned profile,
           const poc::Reference &reference, bool measured, unsigned trial_number,
           unsigned method, unsigned position, const fs::path &out, Logs &logs) {
    poc::check_budget();
    std::vector<poc::Result> timed_answers(RECORD_COUNT), counted_answers(RECORD_COUNT);
    Work ignored{}, work{};
    std::size_t timed_count = 0;
    const auto reset = poc::timed([&] { engine.reset(); });
    const auto horizon = poc::timed([&] { timed_count = process<false>(engine, input, timed_answers, ignored); });
    const auto timed_checked = validate_answers(data, profile, timed_answers, timed_count, reference);
    const auto timed_full = validate_full(engine, reference);
    engine.reset();
    const auto counted_count = process<true>(engine, input, counted_answers, work);
    const auto counted_checked = validate_answers(data, profile, counted_answers, counted_count, reference);
    const auto counted_full = validate_full(engine, reference);
    if (work.decoded_bytes != INPUT_BYTES || work.decoded_records != RECORD_COUNT ||
        work.update_calls != (profile == 0 ? 0 : profile == 1 ? 1 : RECORD_COUNT) ||
        work.update.source_writes != (profile == 0 ? 0 : 1) ||
        work.query.queries != counted_checked || work.query.payload_words != work.query.allow * 8) {
        throw std::runtime_error("literal byte/operation counter mismatch");
    }
    if (method == 0 && (work.update.authorization_evaluations != (profile == 0 ? 0 : 3 * data.k / 4) ||
                        work.update.decision_value_writes != (profile == 0 ? 0 : data.k / 2))) {
        throw std::runtime_error("original EAGER counter mismatch");
    }
    if (method == 3 && (work.bitmap_word_evaluations != (profile == 0 ? 0 : WORDS) ||
                        work.bitmap_changed_bits != (profile == 0 ? 0 : data.k / 2))) {
        throw std::runtime_error("bitmap counter mismatch");
    }
    const bool exported = measured && trial_number == 0;
    if (exported) {
        export_answers(out / "answers" / data.id / (std::string(PROFILES[profile]) + "_" + METHODS[method] + ".bin"),
                       timed_answers, timed_count);
    }
    const auto prefix = key(data, profile, measured, trial_number, method, position);
    logs.measurements << prefix << ',' << INPUT_BYTES << ',' << RECORD_COUNT << ',' << timed_count << ','
        << work.update_calls << ',' << reset.cpu << ',' << reset.wall << ',' << horizon.cpu << ',' << horizon.wall << '\n';
    logs.counters << prefix << ',' << work.decoded_bytes << ',' << work.decoded_records << ','
        << work.update_calls << ',' << work.update.source_writes << ',' << work.update.revision_writes << ','
        << work.update.dependency_edges_visited << ',' << work.update.authorization_evaluations << ','
        << work.query.authorization_evaluations << ',' << work.update.decision_value_writes << ','
        << work.query.decision_value_writes << ',' << work.query.certificate_refreshes << ','
        << work.query.certificate_checks << ',' << work.query.group_version_comparisons << ','
        << work.query.queries << ',' << work.query.allow << ',' << work.query.deny << ',' << work.query.payload_words << ','
        << work.bitmap_word_evaluations << ',' << work.bitmap_group_or_operations << ',' << work.bitmap_word_writes << ','
        << work.bitmap_changed_bits << ',' << work.bitmap_query_bit_tests << '\n';
    logs.audit << prefix << ',' << timed_checked << ',' << counted_checked << ',' << timed_full << ',' << counted_full
        << ",0,0," << (exported ? timed_count : 0) << '\n';
    ++logs.rows;
    if (measured) { ++logs.measured; }
    logs.flush();
    poc::check_budget();
}

template <class Engine>
std::unique_ptr<Engine> construct(const poc::Data &data, const poc::Reference &before, unsigned method, Logs &logs) {
    std::unique_ptr<Engine> engine;
    const auto cost = poc::timed([&] { engine = std::make_unique<Engine>(data); });
    const auto checked = validate_full(*engine, before);
    logs.construction << data.id << ',' << data.k << ',' << data.seed << ',' << METHODS[method] << ','
        << cost.cpu << ',' << cost.wall << ',' << engine->capacity_bytes() << ',' << checked << '\n';
    return engine;
}

void dataset(const fs::path &source, const fs::path &out, std::uint32_t k, std::uint64_t seed, Logs &logs) {
    poc::check_budget();
    std::unique_ptr<poc::Data> data;
    const auto preparation = poc::timed([&] {
        data = std::make_unique<poc::Data>(k, seed);
        verify_source(*data, source);
    });
    logs.data_preparation << data->id << ',' << k << ',' << seed << ',' << preparation.cpu << ','
        << preparation.wall << ',' << N * 67ULL << ',' << N * 4ULL << ',' << data->capacity_bytes() << '\n';
    const auto before = poc::scalar_reference(*data, true, poc::Event::Noop);
    const auto after = poc::scalar_reference(*data, false, poc::Event::Shared);
    auto eager = construct<Original<poc::Method::Eager>>(*data, before, 0, logs);
    auto direct = construct<Original<poc::Method::Direct>>(*data, before, 1, logs);
    auto lazy = construct<Original<poc::Method::Lazy>>(*data, before, 2, logs);
    auto bitset = construct<Bitset>(*data, before, 3, logs);
    for (unsigned profile = 0; profile < PROFILES.size(); ++profile) {
        const auto input = make_trace(*data, profile);
        auto file = poc::open_output(out / "traces" / data->id / (std::string(PROFILES[profile]) + ".bin"), true);
        file.write(reinterpret_cast<const char *>(input.data()), static_cast<std::streamsize>(input.size()));
        file.close();
        const auto &reference = profile == 0 ? before : after;
        for (unsigned phase = 0; phase < 2; ++phase) {
            const auto count = phase == 0 ? poc::WARMUPS : poc::MEASURED;
            for (unsigned run = 0; run < count; ++run) {
                std::vector<unsigned> order{0, 1, 2, 3};
                poc::SplitMix64 rng(seed ^ (static_cast<std::uint64_t>(k) << 32U) ^
                    (profile * 0x9837645ULL) ^ (phase * 0x7821ULL) ^ (run * 0x5ca7a9ULL));
                poc::neutral_shuffle(order, rng);
                for (unsigned position = 0; position < order.size(); ++position) {
                    switch (order[position]) {
                    case 0: trial(*eager, *data, input, profile, reference, phase != 0, run, 0, position, out, logs); break;
                    case 1: trial(*direct, *data, input, profile, reference, phase != 0, run, 1, position, out, logs); break;
                    case 2: trial(*lazy, *data, input, profile, reference, phase != 0, run, 2, position, out, logs); break;
                    case 3: trial(*bitset, *data, input, profile, reference, phase != 0, run, 3, position, out, logs); break;
                    default: throw std::runtime_error("invalid method order");
                    }
                }
            }
        }
    }
    std::cout << "completed " << data->id << " rows=" << logs.rows << '\n' << std::flush;
}

void manifest(const fs::path &out) {
    auto f = poc::open_output(out / "manifest.json");
    f << "{\n  \"schema\":\"fixed-byte-budget-v1\",\n  \"N\":65536,\n"
        << "  \"input_bytes\":100000,\n  \"records\":12500,\n  \"record_bytes\":8,\n"
        << "  \"unit\":\"decimal kB: 100000 bytes, not 100 KiB\",\n"
        << "  \"record_format\":\"op uint8; 3 zero reserved bytes; argument uint32 little-endian\",\n"
        << "  \"operations\":{\"1\":\"read document argument\",\"2\":\"revoke group0; argument must be0\"},\n"
        << "  \"profiles\":[\"READ\",\"CHANGE\",\"REPEAT_REVOKE\"],\n"
        << "  \"profile_meaning\":{\"READ\":\"12500 reads\",\"CHANGE\":\"1 revoke followed by12499 reads\",\"REPEAT_REVOKE\":\"12500 identical revokes; after first all are idempotent no-ops\"},\n"
        << "  \"methods\":[\"EAGER_INDEXED\",\"DIRECT_FACTORED\",\"VERSION_LAZY\",\"BITSET_EAGER\"],\n"
        << "  \"ks\":[64,1024,16384],\n  \"seeds\":[1729,2718,31415],\n"
        << "  \"warmup_trials\":3,\n  \"measured_trials\":17,\n  \"expected_rows\":2160,\n  \"expected_measured_rows\":1836,\n"
        << "  \"address_limit_bytes\":268435456,\n  \"wall_limit_seconds\":180,\n"
        << "  \"answer_export\":\"first measured timed pass; bool uint8 then digest uint64 little-endian for each returned read, in trace order\",\n"
        << "  \"timer\":\"full decoding and processing of exactly100000 local bytes; reset, validation, construction and IO excluded and separately described\",\n"
        << "  \"source_preparation\":\"Regenerate frozen Data and verify every docs.bin field and full queries_qN against supplied source. This setup cost is separate.\",\n"
        << "  \"limitations\":[\"Local representation only; no HTTP/network service or attacker was measured\",\"Equal bytes and records do not imply equal business operations or outputs\",\"Full-state validation can refresh lazy certificates after the timer; every subsequent trial resets\",\"Bitmap word evaluations are not scalar evaluations or physical CPU instructions\"],\n"
        << "  \"compiler\":\"" << __VERSION__ << "\"\n}\n";
}

void status(const fs::path &out, bool complete, const Logs *logs, const std::string &message) {
    auto f = poc::open_output(out / "status.json");
    struct rusage usage {};
    getrusage(RUSAGE_SELF, &usage);
    const auto seconds = std::chrono::duration<double>(std::chrono::steady_clock::now() - poc::PROCESS_START).count();
    f << "{\n  \"complete\":" << (complete ? "true" : "false")
        << ",\n  \"rows\":" << (logs ? logs->rows : 0)
        << ",\n  \"measured_rows\":" << (logs ? logs->measured : 0)
        << ",\n  \"elapsed_wall_seconds\":" << std::setprecision(12) << seconds
        << ",\n  \"maximum_resident_kib\":" << usage.ru_maxrss
        << ",\n  \"message\":\"" << poc::json_string(message) << "\"\n}\n";
}
} // namespace bytepoc

int main(int argc, char **argv) {
    fs::path source, output;
    bool owned = false;
    std::unique_ptr<bytepoc::Logs> logs;
    try {
        for (int i = 1; i < argc; ++i) {
            const std::string option = argv[i];
            if (i + 1 >= argc) { throw std::runtime_error("expected --source DIR --out NEW_DIR"); }
            if (option == "--source") { source = argv[++i]; }
            else if (option == "--out") { output = argv[++i]; }
            else { throw std::runtime_error("unsupported option; bounds cannot be increased"); }
        }
        if (source.empty() || output.empty() || fs::exists(output)) {
            throw std::runtime_error("source required; output must be a new directory");
        }
        poc::set_limits();
        fs::create_directories(output);
        owned = true;
        bytepoc::manifest(output);
        logs = std::make_unique<bytepoc::Logs>(output);
        bytepoc::status(output, false, logs.get(), "running");
        auto calibration = poc::open_output(output / "clock_calibration.csv");
        calibration << "sample,cpu_ns,wall_ns\n";
        for (unsigned i = 0; i < 512; ++i) {
            const auto value = poc::timed([] {});
            calibration << i << ',' << value.cpu << ',' << value.wall << '\n';
        }
        calibration.close();
        for (const auto k : poc::KS) {
            for (const auto seed : poc::SEEDS) { bytepoc::dataset(source, output, k, seed, *logs); }
        }
        if (logs->rows != 2160 || logs->measured != 1836) { throw std::runtime_error("incomplete trial grid"); }
        bytepoc::status(output, true, logs.get(), "all query results and complete final states match scalar reference");
        alarm(0);
        std::cout << "PASS rows=" << logs->rows << " measured=" << logs->measured << '\n';
        return 0;
    } catch (const std::exception &error) {
        if (owned) {
            try { if (logs) { logs->flush(); } bytepoc::status(output, false, logs.get(), error.what()); }
            catch (...) {}
        }
        std::cerr << "ERROR: " << error.what() << '\n';
        return 1;
    }
}
