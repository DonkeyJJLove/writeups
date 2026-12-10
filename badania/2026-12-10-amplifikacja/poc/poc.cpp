#include <algorithm>
#include <array>
#include <atomic>
#include <bit>
#include <chrono>
#include <csignal>
#include <cstdint>
#include <ctime>
#include <filesystem>
#include <fstream>
#include <functional>
#include <iomanip>
#include <iostream>
#include <limits>
#include <memory>
#include <numeric>
#include <stdexcept>
#include <string>
#include <string_view>
#include <sys/resource.h>
#include <unistd.h>
#include <utility>
#include <vector>

namespace fs = std::filesystem;

namespace poc {

constexpr std::uint32_t N = 65536;
constexpr std::array<std::uint32_t, 3> KS{64, 1024, 16384};
constexpr std::array<std::uint64_t, 3> SEEDS{1729, 2718, 31415};
constexpr std::uint8_t INITIAL_MEMBERSHIP = 131;
constexpr unsigned WARMUPS = 3;
constexpr unsigned MEASURED = 17;
constexpr std::uint64_t ADDRESS_LIMIT = 256ULL * 1024ULL * 1024ULL;
constexpr unsigned WALL_LIMIT_SECONDS = 180;

enum class Method : unsigned { Eager, Direct, Lazy };
enum class Event : unsigned { Shared, Local, Unused, Noop };
constexpr std::array<const char *, 3> METHOD_NAMES{
    "EAGER_INDEXED", "DIRECT_FACTORED", "VERSION_LAZY"};
constexpr std::array<const char *, 4> EVENT_NAMES{
    "SHARED_REVOKE", "LOCAL_DENY", "UNUSED_REVOKE", "NOOP"};

volatile std::sig_atomic_t stop_signal = 0;
extern "C" void request_stop(int signum) { stop_signal = signum; }
const auto PROCESS_START = std::chrono::steady_clock::now();

void check_budget() {
    if (stop_signal != 0) {
        throw std::runtime_error("safe stop requested by signal " +
                                 std::to_string(stop_signal));
    }
    const auto seconds = std::chrono::duration<double>(
        std::chrono::steady_clock::now() - PROCESS_START).count();
    if (seconds >= static_cast<double>(WALL_LIMIT_SECONDS)) {
        throw std::runtime_error("180 second wall budget reached at trial boundary");
    }
}

void set_limits() {
    struct rlimit lim {};
    lim.rlim_cur = static_cast<rlim_t>(ADDRESS_LIMIT);
    lim.rlim_max = static_cast<rlim_t>(ADDRESS_LIMIT);
    if (setrlimit(RLIMIT_AS, &lim) != 0) {
        throw std::runtime_error("cannot enforce 256 MiB address space limit");
    }
    std::signal(SIGINT, request_stop);
    std::signal(SIGTERM, request_stop);
    std::signal(SIGALRM, request_stop);
    alarm(WALL_LIMIT_SECONDS);
}

struct TimeNs {
    std::uint64_t cpu = 0;
    std::uint64_t wall = 0;
};

std::uint64_t ns(const timespec &t) {
    return static_cast<std::uint64_t>(t.tv_sec) * 1000000000ULL +
           static_cast<std::uint64_t>(t.tv_nsec);
}

template <class F> TimeNs timed(F &&fn) {
    timespec c0{}, c1{}, w0{}, w1{};
    if (clock_gettime(CLOCK_PROCESS_CPUTIME_ID, &c0) != 0 ||
        clock_gettime(CLOCK_MONOTONIC, &w0) != 0) {
        throw std::runtime_error("clock_gettime failed");
    }
    std::atomic_signal_fence(std::memory_order_seq_cst);
    fn();
    std::atomic_signal_fence(std::memory_order_seq_cst);
    if (clock_gettime(CLOCK_MONOTONIC, &w1) != 0 ||
        clock_gettime(CLOCK_PROCESS_CPUTIME_ID, &c1) != 0) {
        throw std::runtime_error("clock_gettime failed");
    }
    return {ns(c1) - ns(c0), ns(w1) - ns(w0)};
}

struct SplitMix64 {
    std::uint64_t state;
    explicit SplitMix64(std::uint64_t seed) : state(seed) {}
    std::uint64_t next() {
        std::uint64_t z = (state += 0x9e3779b97f4a7c15ULL);
        z = (z ^ (z >> 30U)) * 0xbf58476d1ce4e5b9ULL;
        z = (z ^ (z >> 27U)) * 0x94d049bb133111ebULL;
        return z ^ (z >> 31U);
    }
    std::uint64_t bounded(std::uint64_t bound) {
        const auto threshold = (0ULL - bound) % bound;
        std::uint64_t value;
        do { value = next(); } while (value < threshold);
        return value % bound;
    }
};

template <class T> void neutral_shuffle(std::vector<T> &values, SplitMix64 &rng) {
    for (std::size_t count = values.size(); count > 1; --count) {
        const auto other = static_cast<std::size_t>(rng.bounded(count));
        std::swap(values[count - 1], values[other]);
    }
}

struct Document {
    std::uint8_t acl = 0;
    std::uint8_t direct = 0;
    std::uint8_t deny = 0;
    std::array<std::uint64_t, 8> payload{};
};

struct Data {
    std::uint32_t k;
    std::uint64_t seed;
    std::string id;
    std::vector<Document> docs;
    std::vector<std::uint8_t> initial_deny;
    std::vector<std::uint32_t> dependent_ids;
    std::vector<std::uint32_t> q64;
    std::vector<std::uint32_t> qn;

    Data(std::uint32_t k_in, std::uint64_t seed_in)
        : k(k_in), seed(seed_in),
          id("k" + std::to_string(k) + "_s" + std::to_string(seed)),
          docs(N), initial_deny(N) {
        SplitMix64 facts_rng(seed ^ 0xf0f0dada12345678ULL);
        for (std::uint32_t idn = 0; idn < N; ++idn) {
            auto &doc = docs[idn];
            doc.acl = static_cast<std::uint8_t>(facts_rng.next() & 0x7eULL);
            doc.direct = static_cast<std::uint8_t>(facts_rng.bounded(8) == 0);
            doc.deny = static_cast<std::uint8_t>(facts_rng.bounded(16) == 0);
            SplitMix64 payload_rng(seed ^
                (0xd6e8feb86659fd93ULL * (static_cast<std::uint64_t>(idn) + 1)));
            for (auto &word : doc.payload) { word = payload_rng.next(); }
        }

        std::vector<std::uint32_t> permutation(N - 1);
        std::iota(permutation.begin(), permutation.end(), 1U);
        SplitMix64 dependency_rng(seed ^ 0x91e10da5c79e7b1dULL);
        neutral_shuffle(permutation, dependency_rng);
        dependent_ids.reserve(k);
        dependent_ids.push_back(0);
        dependent_ids.insert(dependent_ids.end(), permutation.begin(),
                             permutation.begin() + static_cast<std::ptrdiff_t>(k - 1));
        std::vector<std::uint8_t> in_dependent(N, 0);
        for (std::uint32_t pos = 0; pos < k; ++pos) {
            auto &doc = docs[dependent_ids[pos]];
            in_dependent[dependent_ids[pos]] = 1;
            doc.acl = static_cast<std::uint8_t>(pos < k / 2 ? 1 :
                       pos < 3 * k / 4 ? 3 : 1);
            doc.direct = static_cast<std::uint8_t>(pos >= 3 * k / 4 && pos < 7 * k / 8);
            doc.deny = static_cast<std::uint8_t>(pos >= 7 * k / 8);
        }
        for (std::uint32_t idn = 0; idn < N; ++idn) {
            initial_deny[idn] = docs[idn].deny;
        }

        auto sampled_dependent = dependent_ids;
        std::vector<std::uint32_t> outside;
        outside.reserve(N - k);
        for (std::uint32_t idn = 0; idn < N; ++idn) {
            if (in_dependent[idn] == 0) { outside.push_back(idn); }
        }
        SplitMix64 sample_dep_rng(seed ^ 0x4a7484aa6ea6e483ULL ^ k);
        SplitMix64 sample_other_rng(seed ^ 0x5cb0a9dcbd41fbd4ULL ^ k);
        neutral_shuffle(sampled_dependent, sample_dep_rng);
        neutral_shuffle(outside, sample_other_rng);
        q64.reserve(64);
        q64.insert(q64.end(), sampled_dependent.begin(), sampled_dependent.begin() + 32);
        q64.insert(q64.end(), outside.begin(), outside.begin() + 32);
        qn.resize(N);
        std::iota(qn.begin(), qn.end(), 0U);
        SplitMix64 full_trace_rng(seed ^ 0x243f6a8885a308d3ULL);
        neutral_shuffle(qn, full_trace_rng);
    }

    std::uint64_t capacity_bytes() const {
        return docs.capacity() * sizeof(Document) + initial_deny.capacity() +
            (dependent_ids.capacity() + q64.capacity() + qn.capacity()) * sizeof(std::uint32_t);
    }
};

struct Result {
    bool allowed = false;
    std::uint64_t digest = 0;
};

struct Reference {
    std::vector<std::uint8_t> allowed;
    std::vector<std::uint64_t> digest;
};

// Deliberately separate scalar evaluator: no call to the measured boolean kernel.
Reference scalar_reference(const Data &data, bool before, Event event) {
    Reference ref{std::vector<std::uint8_t>(N), std::vector<std::uint64_t>(N)};
    unsigned members = INITIAL_MEMBERSHIP;
    if (!before && event == Event::Shared) { members &= ~1U; }
    if (!before && event == Event::Unused) { members &= ~128U; }
    for (std::uint32_t idn = 0; idn < N; ++idn) {
        const auto &doc = data.docs[idn];
        const bool local_block = doc.deny != 0 ||
            (!before && event == Event::Local && idn == 0);
        bool granted = false;
        if (!local_block) {
            if (doc.direct != 0) {
                granted = true;
            } else {
                for (unsigned group = 0; group < 8; ++group) {
                    const unsigned bit = 1U << group;
                    if ((static_cast<unsigned>(doc.acl) & bit) != 0 &&
                        (members & bit) != 0) {
                        granted = true;
                        break;
                    }
                }
            }
        }
        ref.allowed[idn] = static_cast<std::uint8_t>(granted);
        std::uint64_t digest = 0;
        if (granted) {
            for (unsigned word = 0; word < 8; ++word) {
                digest ^= doc.payload[word];
            }
        }
        ref.digest[idn] = digest;
    }
    return ref;
}

std::uint64_t check_reference_changes(const Data &data, Event event,
                                    const Reference &before, const Reference &after) {
    std::vector<std::uint8_t> should_change(N, 0);
    if (event == Event::Shared) {
        for (std::uint32_t i = 0; i < data.k / 2; ++i) {
            should_change[data.dependent_ids[i]] = 1;
        }
    } else if (event == Event::Local) {
        should_change[0] = 1;
    }
    std::uint64_t changed = 0;
    for (std::uint32_t idn = 0; idn < N; ++idn) {
        const bool actual = before.allowed[idn] != after.allowed[idn];
        if (actual != (should_change[idn] != 0)) {
            throw std::runtime_error("reference changed set violates fixed model");
        }
        changed += static_cast<std::uint64_t>(actual);
    }
    return changed;
}

struct Counters {
    std::uint64_t source_writes = 0;
    std::uint64_t revision_writes = 0;
    std::uint64_t dependency_edges_visited = 0;
    std::uint64_t authorization_evaluations = 0;
    std::uint64_t decision_value_writes = 0;
    std::uint64_t certificate_refreshes = 0;
    std::uint64_t certificate_checks = 0;
    std::uint64_t group_version_comparisons = 0;
    std::uint64_t queries = 0;
    std::uint64_t allow = 0;
    std::uint64_t deny = 0;
    std::uint64_t payload_words = 0;
};

struct Certificate {
    std::uint64_t local_revision = 0;
    std::array<std::uint64_t, 8> group_revisions{};
    std::uint8_t required_mask = 0;
    bool allowed = false;
};

template <Method M> class Engine {
    const Data &data_;
    std::uint8_t membership_ = INITIAL_MEMBERSHIP;
    std::vector<std::uint8_t> deny_;
    std::vector<std::uint8_t> decisions_;
    std::vector<std::uint8_t> initial_decisions_;
    std::array<std::vector<std::uint32_t>, 8> reverse_;
    std::vector<std::uint64_t> local_revisions_;
    std::array<std::uint64_t, 8> group_revisions_{};
    std::vector<Certificate> certificates_;
    std::vector<Certificate> initial_certificates_;

    bool kernel(std::uint32_t idn) const {
        const auto &doc = data_.docs[idn];
        return deny_[idn] == 0 &&
            (doc.direct != 0 || (doc.acl & membership_) != 0);
    }

    void stamp(Certificate &certificate, std::uint32_t idn) {
        certificate.local_revision = local_revisions_[idn];
        certificate.required_mask = (deny_[idn] != 0 || data_.docs[idn].direct != 0)
            ? 0 : data_.docs[idn].acl;
        for (unsigned group = 0; group < 8; ++group) {
            if ((certificate.required_mask & (1U << group)) != 0) {
                certificate.group_revisions[group] = group_revisions_[group];
            }
        }
    }

    template <bool Count> void eager_recompute(std::uint32_t idn, Counters &counts) {
        if constexpr (Count) { ++counts.authorization_evaluations; }
        const auto value = static_cast<std::uint8_t>(kernel(idn));
        if (value != decisions_[idn]) {
            decisions_[idn] = value;
            if constexpr (Count) { ++counts.decision_value_writes; }
        }
    }

public:
    explicit Engine(const Data &data) : data_(data), deny_(data.initial_deny) {
        if constexpr (M == Method::Eager) {
            decisions_.resize(N);
            for (std::uint32_t idn = 0; idn < N; ++idn) {
                decisions_[idn] = static_cast<std::uint8_t>(kernel(idn));
                const auto &doc = data_.docs[idn];
                if (doc.direct == 0 && deny_[idn] == 0) {
                    for (unsigned group = 0; group < 8; ++group) {
                        if ((doc.acl & (1U << group)) != 0) {
                            reverse_[group].push_back(idn);
                        }
                    }
                }
            }
            initial_decisions_ = decisions_;
            if (reverse_[0].size() != 3 * data.k / 4 || !reverse_[7].empty()) {
                throw std::runtime_error("reverse index violates fixed model");
            }
        } else if constexpr (M == Method::Lazy) {
            local_revisions_.assign(N, 1);
            group_revisions_.fill(1);
            certificates_.resize(N);
            for (std::uint32_t idn = 0; idn < N; ++idn) {
                certificates_[idn].allowed = kernel(idn);
                stamp(certificates_[idn], idn);
            }
            initial_certificates_ = certificates_;
        }
    }

    void reset() {
        membership_ = INITIAL_MEMBERSHIP;
        deny_ = data_.initial_deny;
        if constexpr (M == Method::Eager) {
            decisions_ = initial_decisions_;
        } else if constexpr (M == Method::Lazy) {
            std::fill(local_revisions_.begin(), local_revisions_.end(), 1);
            group_revisions_.fill(1);
            certificates_ = initial_certificates_;
        }
    }

    template <bool Count> void apply(Event event, Counters &counts) {
        if (event == Event::Local) {
            if (deny_[0] == 0) {
                deny_[0] = 1;
                if constexpr (Count) { ++counts.source_writes; }
                if constexpr (M == Method::Eager) {
                    eager_recompute<Count>(0, counts);
                } else if constexpr (M == Method::Lazy) {
                    ++local_revisions_[0];
                    if constexpr (Count) { ++counts.revision_writes; }
                }
            }
            return;
        }
        std::uint8_t next = membership_;
        if (event == Event::Shared) { next = static_cast<std::uint8_t>(next & 0xfeU); }
        if (event == Event::Unused) { next = static_cast<std::uint8_t>(next & 0x7fU); }
        const auto changed = static_cast<std::uint8_t>(membership_ ^ next);
        if (changed == 0) { return; }
        membership_ = next;
        if constexpr (Count) { ++counts.source_writes; }
        if constexpr (M == Method::Eager || M == Method::Lazy) {
            for (unsigned group = 0; group < 8; ++group) {
                if ((changed & (1U << group)) == 0) { continue; }
                if constexpr (M == Method::Eager) {
                    for (const auto idn : reverse_[group]) {
                        if constexpr (Count) { ++counts.dependency_edges_visited; }
                        eager_recompute<Count>(idn, counts);
                    }
                } else {
                    ++group_revisions_[group];
                    if constexpr (Count) { ++counts.revision_writes; }
                }
            }
        }
    }

    template <bool Count> Result query(std::uint32_t idn, Counters &counts) {
        bool allowed = false;
        if constexpr (Count) { ++counts.queries; }
        if constexpr (M == Method::Eager) {
            allowed = decisions_[idn] != 0;
        } else if constexpr (M == Method::Direct) {
            if constexpr (Count) { ++counts.authorization_evaluations; }
            allowed = kernel(idn);
        } else {
            auto &certificate = certificates_[idn];
            if constexpr (Count) { ++counts.certificate_checks; }
            bool stale = certificate.local_revision != local_revisions_[idn];
            if (!stale) {
                for (unsigned group = 0; group < 8; ++group) {
                    if ((certificate.required_mask & (1U << group)) == 0) { continue; }
                    if constexpr (Count) { ++counts.group_version_comparisons; }
                    if (certificate.group_revisions[group] != group_revisions_[group]) {
                        stale = true;
                        break;
                    }
                }
            }
            if (stale) {
                if constexpr (Count) {
                    ++counts.authorization_evaluations;
                    ++counts.certificate_refreshes;
                }
                const bool fresh = kernel(idn);
                if (certificate.allowed != fresh) {
                    certificate.allowed = fresh;
                    if constexpr (Count) { ++counts.decision_value_writes; }
                }
                stamp(certificate, idn);
            }
            allowed = certificate.allowed;
        }
        if (!allowed) {
            if constexpr (Count) { ++counts.deny; }
            return {false, 0};
        }
        if constexpr (Count) { ++counts.allow; counts.payload_words += 8; }
        const auto &p = data_.docs[idn].payload;
        return {true, p[0] ^ p[1] ^ p[2] ^ p[3] ^ p[4] ^ p[5] ^ p[6] ^ p[7]};
    }

    std::uint64_t validate_materialized(const Reference &ref) const {
        if constexpr (M == Method::Eager) {
            for (std::uint32_t idn = 0; idn < N; ++idn) {
                if (decisions_[idn] != ref.allowed[idn]) {
                    throw std::runtime_error("materialized EAGER decision mismatch at doc " +
                                             std::to_string(idn));
                }
            }
            return N;
        }
        return 0;
    }

    std::uint64_t validate_initial(const Reference &ref) const {
        if constexpr (M == Method::Eager) {
            return validate_materialized(ref);
        } else if constexpr (M == Method::Lazy) {
            for (std::uint32_t idn = 0; idn < N; ++idn) {
                if (certificates_[idn].allowed != (ref.allowed[idn] != 0)) {
                    throw std::runtime_error("initial LAZY certificate mismatch");
                }
            }
            return N;
        }
        return 0;
    }

    std::uint64_t index_entries() const {
        std::uint64_t result = 0;
        for (const auto &entries : reverse_) { result += entries.size(); }
        return result;
    }

    std::uint64_t capacity_bytes() const {
        std::uint64_t result = sizeof(*this) + deny_.capacity() +
            decisions_.capacity() + initial_decisions_.capacity() +
            local_revisions_.capacity() * sizeof(std::uint64_t) +
            (certificates_.capacity() + initial_certificates_.capacity()) * sizeof(Certificate);
        for (const auto &entries : reverse_) {
            result += entries.capacity() * sizeof(std::uint32_t);
        }
        return result;
    }
};

std::ofstream open_output(const fs::path &path, bool binary = false) {
    fs::create_directories(path.parent_path());
    std::ofstream out(path, std::ios::out | std::ios::trunc |
                      (binary ? std::ios::binary : std::ios::openmode(0)));
    if (!out) { throw std::runtime_error("cannot open " + path.string()); }
    out.exceptions(std::ios::badbit | std::ios::failbit);
    return out;
}

void write_u32(std::ostream &out, std::uint32_t value) {
    std::array<char, 4> buffer{};
    for (unsigned i = 0; i < 4; ++i) {
        buffer[i] = static_cast<char>((value >> (8 * i)) & 0xffU);
    }
    out.write(buffer.data(), static_cast<std::streamsize>(buffer.size()));
}

void write_u64(std::ostream &out, std::uint64_t value) {
    std::array<char, 8> buffer{};
    for (unsigned i = 0; i < 8; ++i) {
        buffer[i] = static_cast<char>((value >> (8 * i)) & 0xffULL);
    }
    out.write(buffer.data(), static_cast<std::streamsize>(buffer.size()));
}

void write_ids(const fs::path &path, const std::vector<std::uint32_t> &ids) {
    auto out = open_output(path, true);
    for (const auto idn : ids) { write_u32(out, idn); }
}

void write_reference(const fs::path &bitmap_path, const fs::path &digest_path,
                     const Reference &ref) {
    auto bitmap = open_output(bitmap_path, true);
    bitmap.write(reinterpret_cast<const char *>(ref.allowed.data()),
                 static_cast<std::streamsize>(ref.allowed.size()));
    auto digests = open_output(digest_path, true);
    for (const auto value : ref.digest) { write_u64(digests, value); }
}

void export_data(const fs::path &root, const Data &data, const Reference &before) {
    const auto path = root / "datasets" / data.id;
    auto meta = open_output(path / "meta.json");
    meta << "{\n  \"id\":\"" << data.id << "\",\n  \"N\":" << N
         << ",\n  \"K\":" << data.k << ",\n  \"seed\":" << data.seed
         << ",\n  \"initial_membership\":" << static_cast<unsigned>(INITIAL_MEMBERSHIP)
         << ",\n  \"docs_format\":\"<BBB8Q\",\n  \"docs_record_bytes\":67,\n"
         << "  \"id_is_record_index\":true\n}\n";
    auto docs = open_output(path / "docs.bin", true);
    for (const auto &doc : data.docs) {
        docs.put(static_cast<char>(doc.acl));
        docs.put(static_cast<char>(doc.direct));
        docs.put(static_cast<char>(doc.deny));
        for (const auto word : doc.payload) { write_u64(docs, word); }
    }
    write_ids(path / "dependent_ids.u32le", data.dependent_ids);
    write_ids(path / "queries_q64.u32le", data.q64);
    write_ids(path / "queries_qN.u32le", data.qn);
    write_reference(path / "before_expected.u8", path / "before_expected.digest.u64le", before);
}

void export_actual(const fs::path &event_path, Method method,
                   const std::vector<std::uint32_t> &trace,
                   const std::vector<Result> &results) {
    if (trace.size() != N || results.size() != N) {
        throw std::runtime_error("full export requires all documents");
    }
    Reference actual{std::vector<std::uint8_t>(N), std::vector<std::uint64_t>(N)};
    for (std::size_t i = 0; i < trace.size(); ++i) {
        actual.allowed[trace[i]] = static_cast<std::uint8_t>(results[i].allowed);
        actual.digest[trace[i]] = results[i].digest;
    }
    const auto prefix = std::string("after_") + METHOD_NAMES[static_cast<unsigned>(method)];
    write_reference(event_path / (prefix + ".u8"),
                    event_path / (prefix + ".digest.u64le"), actual);
}

constexpr const char *IDENTITY_HEADER =
    "dataset_id,K,seed,event,Q,phase,trial,method,method_position";
constexpr const char *COUNTER_HEADER =
    "source_writes,revision_writes,dependency_edges_visited,authorization_evaluations,"
    "decision_value_writes,certificate_refreshes,certificate_checks,group_version_comparisons,"
    "queries,allow,deny,payload_words";

struct Logs {
    std::ofstream measurements;
    std::ofstream counters;
    std::ofstream audit;
    std::ofstream init;
    std::ofstream data_init;
    std::ofstream reference;
    std::uint64_t completed_rows = 0;
    std::uint64_t measured_rows = 0;

    explicit Logs(const fs::path &root)
        : measurements(open_output(root / "measurements.csv")),
          counters(open_output(root / "counters.csv")),
          audit(open_output(root / "audit.csv")),
          init(open_output(root / "init.csv")),
          data_init(open_output(root / "data_init.csv")),
          reference(open_output(root / "reference.csv")) {
        measurements << IDENTITY_HEADER << ",reset_cpu_ns,reset_wall_ns,update_cpu_ns,update_wall_ns,"
            "query_cpu_ns,query_wall_ns,horizon_cpu_ns,horizon_wall_ns,U,K_event,L\n";
        counters << IDENTITY_HEADER << ",scope," << COUNTER_HEADER << '\n';
        audit << IDENTITY_HEADER << ",timed_checked,counted_checked,timed_mismatches,counted_mismatches,"
            "eager_materialized_checked,eager_materialized_mismatches,counted_eager_materialized_checked,"
            "counted_eager_materialized_mismatches\n";
        init << "dataset_id,K,seed,method,construction_cpu_ns,construction_wall_ns,"
            "estimated_owned_capacity_bytes,initial_authorization_evaluations,index_entries,certificate_count\n";
        data_init << "dataset_id,K,seed,generation_cpu_ns,generation_wall_ns,export_cpu_ns,"
            "export_wall_ns,estimated_capacity_bytes\n";
        reference << "dataset_id,K,seed,event,U,K_event,L,before_checked,after_checked,"
            "changed_set_mismatches,reference_cpu_ns,reference_wall_ns\n";
    }

    void flush_trial() {
        measurements.flush();
        counters.flush();
        audit.flush();
    }
};

std::string identity(const Data &data, Event event, std::size_t q,
                     bool measured, unsigned trial, Method method, unsigned position) {
    return data.id + "," + std::to_string(data.k) + "," + std::to_string(data.seed) + "," +
        EVENT_NAMES[static_cast<unsigned>(event)] + "," + std::to_string(q) + "," +
        (measured ? "measured" : "warmup") + "," + std::to_string(trial) + "," +
        METHOD_NAMES[static_cast<unsigned>(method)] + "," + std::to_string(position);
}

void write_counts(std::ostream &out, const std::string &key, const char *scope,
                  const Counters &c) {
    out << key << ',' << scope << ',' << c.source_writes << ',' << c.revision_writes << ','
        << c.dependency_edges_visited << ',' << c.authorization_evaluations << ','
        << c.decision_value_writes << ',' << c.certificate_refreshes << ','
        << c.certificate_checks << ',' << c.group_version_comparisons << ','
        << c.queries << ',' << c.allow << ',' << c.deny << ',' << c.payload_words << '\n';
}

std::uint64_t validate_results(const std::vector<std::uint32_t> &trace,
                               const std::vector<Result> &actual, const Reference &reference) {
    if (trace.size() != actual.size()) { throw std::runtime_error("result size mismatch"); }
    for (std::size_t i = 0; i < trace.size(); ++i) {
        const auto idn = trace[i];
        if (actual[i].allowed != (reference.allowed[idn] != 0) ||
            actual[i].digest != reference.digest[idn]) {
            throw std::runtime_error("individual query mismatch at doc " + std::to_string(idn));
        }
    }
    return trace.size();
}

template <Method M> void run_row(Engine<M> &engine, const Data &data, Event event,
                                const std::vector<std::uint32_t> &trace,
                                const Reference &after, bool measured, unsigned trial,
                                unsigned position, std::uint64_t l, Logs &logs,
                                const fs::path &event_path, bool &exported) {
    check_budget();
    const auto key = identity(data, event, trace.size(), measured, trial, M, position);
    std::vector<Result> timed_results(trace.size());
    std::vector<Result> counted_results(trace.size());
    Counters unused{}, update_counts{}, query_counts{};

    const auto reset = timed([&] { engine.reset(); });
    const auto update = timed([&] { engine.template apply<false>(event, unused); });
    TimeNs query{};
    if (!trace.empty()) {
        query = timed([&] {
            for (std::size_t i = 0; i < trace.size(); ++i) {
                timed_results[i] = engine.template query<false>(trace[i], unused);
            }
        });
    }
    // EAGER queries are read-only: checking here verifies the post-update state
    // without an untimed full-state scan warming its cache before the query block.
    const auto materialized_checked = engine.validate_materialized(after);
    const auto timed_checked = validate_results(trace, timed_results, after);

    // Independent instrumentation pass, outside every reported update/query timer.
    engine.reset();
    engine.template apply<true>(event, update_counts);
    const auto counted_materialized_checked = engine.validate_materialized(after);
    for (std::size_t i = 0; i < trace.size(); ++i) {
        counted_results[i] = engine.template query<true>(trace[i], query_counts);
    }
    const auto counted_checked = validate_results(trace, counted_results, after);

    const std::uint64_t u = event == Event::Noop ? 0 : 1;
    const std::uint64_t k_event = event == Event::Shared ? data.k : 0;
    if (update_counts.source_writes != u) {
        throw std::runtime_error("source write count mismatch");
    }
    if constexpr (M == Method::Eager) {
        const auto r = event == Event::Shared ? 3 * data.k / 4 :
            event == Event::Local ? 1U : 0U;
        if (update_counts.authorization_evaluations != r ||
            update_counts.decision_value_writes != l ||
            update_counts.dependency_edges_visited != (event == Event::Shared ? r : 0)) {
            throw std::runtime_error("EAGER literal work counter mismatch");
        }
    }
    if (query_counts.queries != trace.size() ||
        query_counts.allow + query_counts.deny != trace.size() ||
        query_counts.payload_words != query_counts.allow * 8) {
        throw std::runtime_error("query count accounting mismatch");
    }

    if (!exported && trace.size() == N) {
        export_actual(event_path, M, trace, timed_results);
        exported = true;
    }
    logs.measurements << key << ',' << reset.cpu << ',' << reset.wall << ','
        << update.cpu << ',' << update.wall << ',' << query.cpu << ',' << query.wall << ','
        << update.cpu + query.cpu << ',' << update.wall + query.wall << ','
        << u << ',' << k_event << ',' << l << '\n';
    write_counts(logs.counters, key, "update", update_counts);
    write_counts(logs.counters, key, "query", query_counts);
    logs.audit << key << ',' << timed_checked << ',' << counted_checked << ",0,0,"
        << materialized_checked << ",0," << counted_materialized_checked << ",0\n";
    logs.flush_trial();
    ++logs.completed_rows;
    if (measured) { ++logs.measured_rows; }
    check_budget();
}

template <Method M> std::unique_ptr<Engine<M>> construct_engine(
        const Data &data, const Reference &before, Logs &logs) {
    std::unique_ptr<Engine<M>> engine;
    const auto cost = timed([&] { engine = std::make_unique<Engine<M>>(data); });
    engine->validate_initial(before);
    logs.init << data.id << ',' << data.k << ',' << data.seed << ','
        << METHOD_NAMES[static_cast<unsigned>(M)] << ',' << cost.cpu << ',' << cost.wall << ','
        << engine->capacity_bytes() << ',' << (M == Method::Direct ? 0 : N) << ','
        << engine->index_entries() << ',' << (M == Method::Lazy ? N : 0) << '\n';
    logs.init.flush();
    return engine;
}

void run_dataset(const fs::path &root, std::uint32_t k, std::uint64_t seed, Logs &logs) {
    check_budget();
    std::unique_ptr<Data> owned_data;
    const auto generation = timed([&] { owned_data = std::make_unique<Data>(k, seed); });
    const auto &data = *owned_data;
    const auto before = scalar_reference(data, true, Event::Noop);
    std::uint64_t dependent_allowed = 0;
    for (const auto idn : data.dependent_ids) { dependent_allowed += before.allowed[idn]; }
    if (dependent_allowed != 7 * k / 8 || data.docs[0].acl != 1 ||
        data.docs[0].deny != 0 || data.docs[0].direct != 0) {
        throw std::runtime_error("initial dependent data violates fixed model");
    }
    const auto export_cost = timed([&] { export_data(root, data, before); });
    logs.data_init << data.id << ',' << k << ',' << seed << ',' << generation.cpu << ','
        << generation.wall << ',' << export_cost.cpu << ',' << export_cost.wall << ','
        << data.capacity_bytes() << '\n';
    logs.data_init.flush();
    auto eager = construct_engine<Method::Eager>(data, before, logs);
    auto direct = construct_engine<Method::Direct>(data, before, logs);
    auto lazy = construct_engine<Method::Lazy>(data, before, logs);
    const std::vector<std::uint32_t> empty;

    for (unsigned ei = 0; ei < EVENT_NAMES.size(); ++ei) {
        const auto event = static_cast<Event>(ei);
        const auto event_path = root / "datasets" / data.id / "events" / EVENT_NAMES[ei];
        Reference after;
        std::uint64_t l = 0;
        const auto reference_cost = timed([&] {
            after = scalar_reference(data, false, event);
            l = check_reference_changes(data, event, before, after);
        });
        write_reference(event_path / "after_expected.u8",
                        event_path / "after_expected.digest.u64le", after);
        logs.reference << data.id << ',' << k << ',' << seed << ',' << EVENT_NAMES[ei] << ','
            << (event == Event::Noop ? 0 : 1) << ',' << (event == Event::Shared ? k : 0) << ','
            << l << ',' << N << ',' << N << ",0," << reference_cost.cpu << ','
            << reference_cost.wall << '\n';
        logs.reference.flush();
        std::array<bool, 3> exported{false, false, false};
        for (unsigned qi = 0; qi < 3; ++qi) {
            const auto &trace = qi == 0 ? empty : qi == 1 ? data.q64 : data.qn;
            for (unsigned repetition = 0; repetition < WARMUPS + MEASURED; ++repetition) {
                const bool measured = repetition >= WARMUPS;
                const unsigned trial = measured ? repetition - WARMUPS : repetition;
                std::vector<unsigned> order{0, 1, 2};
                SplitMix64 order_rng(seed ^ (static_cast<std::uint64_t>(k) << 32U) ^
                    (static_cast<std::uint64_t>(ei) << 24U) ^
                    (static_cast<std::uint64_t>(qi) << 16U) ^
                    static_cast<std::uint64_t>(repetition) ^ 0xa4093822299f31d0ULL);
                neutral_shuffle(order, order_rng);
                for (unsigned position = 0; position < order.size(); ++position) {
                    switch (order[position]) {
                    case 0:
                        run_row(*eager, data, event, trace, after, measured, trial, position,
                                l, logs, event_path, exported[0]);
                        break;
                    case 1:
                        run_row(*direct, data, event, trace, after, measured, trial, position,
                                l, logs, event_path, exported[1]);
                        break;
                    case 2:
                        run_row(*lazy, data, event, trace, after, measured, trial, position,
                                l, logs, event_path, exported[2]);
                        break;
                    default: throw std::runtime_error("invalid method permutation");
                    }
                }
            }
        }
        if (!std::all_of(exported.begin(), exported.end(), [](bool value) { return value; })) {
            throw std::runtime_error("missing fully checked output export");
        }
        std::cout << "completed " << data.id << ' ' << EVENT_NAMES[ei]
                  << " measured_rows=" << logs.measured_rows << '\n' << std::flush;
    }
}

struct Options {
    std::string suite;
    fs::path output;
    unsigned start = 0;
    unsigned count = 9;
    bool range_set = false;
};

unsigned parse_unsigned(const std::string &text) {
    std::size_t used = 0;
    const auto parsed = std::stoul(text, &used, 10);
    if (used != text.size() || parsed > std::numeric_limits<unsigned>::max()) {
        throw std::runtime_error("invalid bounded integer: " + text);
    }
    return static_cast<unsigned>(parsed);
}

Options parse_options(int argc, char **argv) {
    Options result;
    for (int i = 1; i < argc; ++i) {
        const std::string arg = argv[i];
        if (arg == "--help") {
            std::cout << "Usage: poc --suite smoke|main --out DIR "
                "[--dataset-start 0..8 --dataset-count 1..9]\n"
                "smoke: first fixed dataset; main: all9 or fixed bounded subrange.\n";
            std::exit(0);
        }
        if (i + 1 >= argc) { throw std::runtime_error("missing value for " + arg); }
        const std::string value = argv[++i];
        if (arg == "--suite") { result.suite = value; }
        else if (arg == "--out") { result.output = value; }
        else if (arg == "--dataset-start") {
            result.start = parse_unsigned(value);
            result.range_set = true;
        } else if (arg == "--dataset-count") {
            result.count = parse_unsigned(value);
            result.range_set = true;
        } else { throw std::runtime_error("unknown argument: " + arg); }
    }
    if ((result.suite != "smoke" && result.suite != "main") || result.output.empty()) {
        throw std::runtime_error("--suite smoke|main and --out DIR are required");
    }
    if (result.suite == "smoke") {
        if (result.range_set) { throw std::runtime_error("smoke has one fixed dataset, no ranges"); }
        result.start = 0;
        result.count = 1;
    }
    if (result.start >= 9 || result.count < 1 || result.count > 9 ||
        result.start + result.count > 9) {
        throw std::runtime_error("dataset range exceeds the9 predeclared datasets");
    }
    if (fs::exists(result.output) && !fs::is_empty(result.output)) {
        throw std::runtime_error("output must be new or empty; completed raw data are never overwritten");
    }
    return result;
}

void write_manifest(const Options &options) {
    auto out = open_output(options.output / "manifest.json");
    out << "{\n  \"schema_version\":1,\n  \"suite\":\"" << options.suite
        << "\",\n  \"N\":" << N << ",\n  \"ks\":[64,1024,16384],\n"
        << "  \"seeds\":[1729,2718,31415],\n  \"warmup_trials\":" << WARMUPS
        << ",\n  \"measured_trials\":" << MEASURED << ",\n"
        << "  \"query_counts\":[0,64,65536],\n"
        << "  \"methods\":[\"EAGER_INDEXED\",\"DIRECT_FACTORED\",\"VERSION_LAZY\"],\n"
        << "  \"events\":[\"SHARED_REVOKE\",\"LOCAL_DENY\",\"UNUSED_REVOKE\",\"NOOP\"],\n"
        << "  \"address_limit_bytes\":" << ADDRESS_LIMIT << ",\n"
        << "  \"wall_limit_seconds\":" << WALL_LIMIT_SECONDS << ",\n"
        << "  \"selected_dataset_indices\":[";
    for (unsigned i = 0; i < options.count; ++i) {
        if (i != 0) { out << ','; }
        out << options.start + i;
    }
    out << "],\n  \"datasets\":[\n";
    for (unsigned i = 0; i < options.count; ++i) {
        const unsigned index = options.start + i;
        const auto k = KS[index / 3];
        const auto seed = SEEDS[index % 3];
        const auto id = "k" + std::to_string(k) + "_s" + std::to_string(seed);
        if (i != 0) { out << ",\n"; }
        out << "    {\"id\":\"" << id << "\",\"N\":" << N << ",\"K\":" << k
            << ",\"seed\":" << seed << ",\"path\":\"datasets/" << id << "\"}";
    }
    out << "\n  ],\n  \"clock_wrapper_order\":\"cpu_start,wall_start,body,wall_end,cpu_end\",\n"
        << "  \"counter_pass\":\"separate reset+event+same query trace for every timing row\",\n"
        << "  \"query_export\":\"first fully checked Q=N pass per event and method, by document id\",\n"
        << "  \"K_event_definition\":\"ACLs containing the changed membership group;0 for local/noop\",\n"
        << "  \"build_standard\":\"C++20\",\n  \"compiler\":\"" << __VERSION__ << "\"\n}\n";
}

std::string json_string(const std::string &value) {
    std::string output;
    for (const char ch : value) {
        if (ch == '\\' || ch == '"') { output.push_back('\\'); }
        if (ch == '\n') { output += "\\n"; }
        else if (static_cast<unsigned char>(ch) >= 0x20U) { output.push_back(ch); }
    }
    return output;
}

void write_status(const fs::path &root, bool complete, const Logs *logs,
                  const std::string &message) {
    auto out = open_output(root / "status.json");
    struct rusage usage {};
    getrusage(RUSAGE_SELF, &usage);
    const double elapsed = std::chrono::duration<double>(
        std::chrono::steady_clock::now() - PROCESS_START).count();
    out << "{\n  \"complete\":" << (complete ? "true" : "false")
        << ",\n  \"completed_rows\":" << (logs == nullptr ? 0 : logs->completed_rows)
        << ",\n  \"measured_rows\":" << (logs == nullptr ? 0 : logs->measured_rows)
        << ",\n  \"elapsed_wall_seconds\":" << std::setprecision(9) << elapsed
        << ",\n  \"maximum_resident_kib\":" << usage.ru_maxrss
        << ",\n  \"message\":\"" << json_string(message) << "\"\n}\n";
}

} // namespace poc

int main(int argc, char **argv) {
    using namespace poc;
    Options options;
    std::unique_ptr<Logs> logs;
    bool output_owned = false;
    try {
        options = parse_options(argc, argv);
        set_limits();
        fs::create_directories(options.output);
        output_owned = true;
        write_manifest(options);
        logs = std::make_unique<Logs>(options.output);
        write_status(options.output, false, logs.get(), "running");
        auto calibration = open_output(options.output / "clock_calibration.csv");
        calibration << "sample,cpu_ns,wall_ns\n";
        for (unsigned i = 0; i < 512; ++i) {
            const auto overhead = timed([] {});
            calibration << i << ',' << overhead.cpu << ',' << overhead.wall << '\n';
        }
        calibration.flush();
        for (unsigned i = 0; i < options.count; ++i) {
            const auto index = options.start + i;
            run_dataset(options.output, KS[index / 3], SEEDS[index % 3], *logs);
        }
        const auto expected = static_cast<std::uint64_t>(options.count) * 4 * 3 * MEASURED * 3;
        if (logs->measured_rows != expected) { throw std::runtime_error("incomplete measured row count"); }
        write_status(options.output, true, logs.get(), "all individual answers and materialized states verified");
        alarm(0);
        std::cout << "complete measured_rows=" << logs->measured_rows
                  << " total_rows=" << logs->completed_rows << '\n';
        return 0;
    } catch (const std::exception &error) {
        std::cerr << "ERROR: " << error.what() << '\n';
        if (output_owned) {
            try {
                if (logs) { logs->flush_trial(); }
                write_status(options.output, false, logs.get(), error.what());
            } catch (...) { /* Preserve original failure; completed flushed CSV rows remain. */ }
        }
        return 1;
    }
}
