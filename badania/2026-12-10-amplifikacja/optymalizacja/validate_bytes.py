#!/usr/bin/env python3
"""Independent stdlib replay of fixed 100,000-byte local PoC exports.

No C++ is imported or executed. The oracle is reconstructed from document facts
and memberships. Exported answers are the first measured pass only; all-trial
audit coverage is checked separately and is not an independent replay of every
timed trial or of every final C++ state.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import struct
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path


N = 65536
KS = (64, 1024, 16384)
SEEDS = (1729, 2718, 31415)
PROFILES = ("READ", "CHANGE", "REPEAT_REVOKE")
METHODS = ("EAGER_INDEXED", "DIRECT_FACTORED", "VERSION_LAZY", "BITSET_EAGER")
PHASES = (("warmup", 3), ("measured", 17))
RECORDS = 12500
INPUT_BYTES = 100000
DOC = struct.Struct("<BBB8Q")
IDENTIFIER = struct.Struct("<I")
COMMAND = struct.Struct("<BBBBI")
ANSWER = struct.Struct("<BQ")
KEY_FIELDS = ("dataset_id", "K", "seed", "profile", "phase", "trial", "method", "method_position")
COUNTER_FIELDS = (
    "decoded_bytes", "decoded_records", "update_calls", "source_writes", "revision_writes",
    "dependency_edges_visited", "update_scalar_authorization_evaluations",
    "query_scalar_authorization_evaluations", "update_decision_value_writes",
    "query_decision_value_writes", "certificate_refreshes", "certificate_checks",
    "group_version_comparisons", "queries", "allow", "deny", "payload_words",
    "bitmap_word_evaluations", "bitmap_group_or_operations", "bitmap_word_writes",
    "bitmap_changed_bits", "bitmap_query_bit_tests",
)
MEASUREMENT_FIELDS = (
    "input_bytes", "records", "queries", "update_calls", "reset_cpu_ns", "reset_wall_ns",
    "horizon_cpu_ns", "horizon_wall_ns",
)
AUDIT_FIELDS = (
    "timed_query_checked", "counted_query_checked", "timed_full_state_checked",
    "counted_full_state_checked", "timed_mismatches", "counted_mismatches", "exported_answers",
)


class ValidationError(Exception):
    pass


def require(condition, message):
    if not condition:
        raise ValidationError(message)


def integer(value, label):
    try:
        number = int(value)
    except (TypeError, ValueError):
        raise ValidationError(f"{label}: expected an integer") from None
    require(number >= 0, f"{label}: negative value")
    return number


def oracle(acl, direct, deny, memberships):
    if deny:
        return 0
    if direct:
        return 1
    document_groups = {g for g in range(8) if acl & (1 << g)}
    return int(bool(document_groups.intersection(memberships)))


class Validator:
    def __init__(self, source, results):
        self.source = source.resolve()
        self.results = results.resolve()
        self.expected = {}
        self.dataset_labels = {}
        self.report = {
            "schema": "independent-fixed-byte-validation-v1",
            "status": "INCOMPLETE",
            "generated_at_utc": datetime.now(timezone.utc).isoformat(),
            "validator_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "python_version": sys.version,
            "scope": {
                "independently_replayed_answer_exports": "First measured timed pass, 899964 Boolean-plus-digest answers across nine datasets, four methods, and READ/CHANGE; REPEAT_REVOKE exports are empty.",
                "all_trial_audits": "CSV identity, coverage, literal counts, and zero recorded mismatches only. These checks do not independently execute the other timed/counting passes or replay their full final states.",
                "oracle": "Document facts and eight group predicates, with local deny priority. No benchmark implementation, generated reference vector, or C++ state is imported.",
                "bitmap_counts": "Logical 64-bit word positions, group ORs, changed output words, changed decision bits, and query bit tests; not scalar evaluations or physical CPU instructions.",
            },
            "totals": Counter(),
            "datasets": [],
            "input_sha256": {},
            "limitations": [
                "Validates existing local exports; it does not rerun or retime the benchmark.",
                "Full-state C++ validation counts are audit evidence, not independently exported full-state vectors of the new methods.",
                "CPU and wall values are checked for structure and non-negativity; correctness checks do not authenticate the measurement environment or prove performance.",
                "Equal encoded input length does not imply equal operations, payload reads, or business outcomes.",
                "No network service, attacker cost, availability, DoS, or DDoS is established.",
            ],
        }

    def read(self, area, relative):
        base = self.source if area == "source" else self.results
        relative = Path(relative)
        path = (base / relative).resolve()
        require(path.is_relative_to(base), "read path escaped its input tree")
        raw = path.read_bytes()
        self.report["input_sha256"][f"{area}/{relative.as_posix()}"] = hashlib.sha256(raw).hexdigest()
        return raw

    def json(self, area, relative):
        return json.loads(self.read(area, relative))

    def rows(self, relative, columns):
        reader = csv.DictReader(io.StringIO(self.read("results", relative).decode("utf-8-sig")))
        require(reader.fieldnames is not None, f"{relative}: missing header")
        require(len(reader.fieldnames) == len(set(reader.fieldnames)), f"{relative}: duplicate column")
        require(set(reader.fieldnames) == set(columns), f"{relative}: unexpected columns")
        rows = list(reader)
        require(all(None not in row and None not in row.values() for row in rows),
                f"{relative}: malformed CSV row")
        return rows

    def validate_manifest(self):
        manifest = self.json("results", "manifest.json")
        expected = {
            "schema": "fixed-byte-budget-v1", "N": N, "input_bytes": INPUT_BYTES,
            "records": RECORDS, "record_bytes": 8, "profiles": list(PROFILES),
            "methods": list(METHODS), "ks": list(KS), "seeds": list(SEEDS),
            "warmup_trials": 3, "measured_trials": 17, "expected_rows": 2160,
            "expected_measured_rows": 1836, "address_limit_bytes": 256 * 1024 * 1024,
            "wall_limit_seconds": 180,
        }
        for field, value in expected.items():
            require(manifest.get(field) == value, f"manifest: unexpected {field}")
        original = self.json("source", "manifest.json")
        require(original["N"] == N and original["ks"] == list(KS) and original["seeds"] == list(SEEDS),
                "source manifest differs from the declared frozen family")
        expected_ids = {f"k{k}_s{s}" for k in KS for s in SEEDS}
        ids = [entry["id"] for entry in original["datasets"]]
        require(len(ids) == 9 and set(ids) == expected_ids, "source dataset coverage differs")

    def validate_dataset(self, k, seed):
        dataset_id = f"k{k}_s{seed}"
        self.dataset_labels[dataset_id] = (k, seed)
        prefix = Path("datasets") / dataset_id
        meta = self.json("source", prefix / "meta.json")
        require(meta["id"] == dataset_id and meta["N"] == N and meta["K"] == k and meta["seed"] == seed,
                f"{dataset_id}: incorrect metadata")
        require(meta["initial_membership"] == 131, f"{dataset_id}: unexpected initial membership")
        raw = self.read("source", prefix / "docs.bin")
        require(DOC.size == 67 and len(raw) == N * DOC.size, f"{dataset_id}: malformed documents")
        facts, digests = [], []
        for record in DOC.iter_unpack(raw):
            acl, direct, deny = record[:3]
            require(direct in (0, 1) and deny in (0, 1), "non-Boolean document fact")
            facts.append((acl, direct, deny))
            digest = 0
            for word in record[3:]:
                digest ^= word
            digests.append(digest)
        dep_raw = self.read("source", prefix / "dependent_ids.u32le")
        require(len(dep_raw) == 4 * k, f"{dataset_id}: malformed dependent IDs")
        dependent = [entry[0] for entry in IDENTIFIER.iter_unpack(dep_raw)]
        require(len(set(dependent)) == k and dependent[0] == 0 and all(i < N for i in dependent),
                f"{dataset_id}: invalid dependent selection")
        dep_set = set(dependent)
        for rank, document_id in enumerate(dependent):
            expected_fact = ((1, 0, 0) if rank < k // 2 else
                             (3, 0, 0) if rank < 3 * k // 4 else
                             (1, 1, 0) if rank < 7 * k // 8 else (1, 0, 1))
            require(facts[document_id] == expected_fact, f"{dataset_id}: source partition differs")
        require(all(not (acl & 129) for i, (acl, _, _) in enumerate(facts) if i not in dep_set),
                f"{dataset_id}: unrelated ACL depends on group 0 or 7")
        qraw = self.read("source", prefix / "queries_qN.u32le")
        require(len(qraw) == N * 4, f"{dataset_id}: wrong full trace length")
        qn = [entry[0] for entry in IDENTIFIER.iter_unpack(qraw)]
        require(set(qn) == set(range(N)), f"{dataset_id}: full trace is not a permutation")
        before = bytes(oracle(*fact, {0, 1, 7}) for fact in facts)
        after = bytes(oracle(*fact, {1, 7}) for fact in facts)
        changed_ids = {i for i in range(N) if before[i] != after[i]}
        require(changed_ids == set(dependent[:k // 2]), f"{dataset_id}: incorrect semantic change set")
        required_masks = [acl if not (direct or deny) else 0 for acl, direct, deny in facts]
        affected = {i for i, mask in enumerate(required_masks) if mask & 1}
        require(len(affected) == 3 * k // 4, f"{dataset_id}: unexpected inverse-index candidates")
        bitmap_changed_words = len({i // 64 for i in changed_ids})
        self.report["totals"]["independent_full_reference_decisions_computed"] += 2 * N
        dataset_report = {"dataset": dataset_id, "K": k, "seed": seed,
                          "semantic_changed_decisions": len(changed_ids),
                          "inverse_index_candidates": len(affected),
                          "bitmap_changed_words": bitmap_changed_words, "profiles": {}}

        for profile in PROFILES:
            trace = self.read("results", Path("traces") / dataset_id / f"{profile}.bin")
            require(len(trace) == INPUT_BYTES and COMMAND.size == 8, f"{dataset_id}/{profile}: wrong byte budget")
            query_ids = []
            update_calls = 0
            for position, (op, r1, r2, r3, argument) in enumerate(COMMAND.iter_unpack(trace)):
                should_revoke = profile == "REPEAT_REVOKE" or (profile == "CHANGE" and position == 0)
                require((r1, r2, r3) == (0, 0, 0), "nonzero reserved command bytes")
                require(op == (2 if should_revoke else 1), f"{dataset_id}/{profile}: wrong operation at {position}")
                require(argument == (0 if should_revoke else qn[position]),
                        f"{dataset_id}/{profile}: wrong argument at {position}")
                if should_revoke:
                    update_calls += 1
                else:
                    query_ids.append(argument)
            require(update_calls == (0 if profile == "READ" else 1 if profile == "CHANGE" else RECORDS),
                    "wrong update-call count")
            current = before if profile == "READ" else after
            changed = profile != "READ"
            allowed = sum(current[i] for i in query_ids)
            query_count = len(query_ids)
            base = dict.fromkeys(COUNTER_FIELDS, 0)
            base.update(decoded_bytes=INPUT_BYTES, decoded_records=RECORDS,
                        update_calls=update_calls, source_writes=int(changed),
                        queries=query_count, allow=allowed, deny=query_count - allowed,
                        payload_words=allowed * 8)
            for method in METHODS:
                expected = base.copy()
                if method == "EAGER_INDEXED":
                    expected["dependency_edges_visited"] = len(affected) if changed else 0
                    expected["update_scalar_authorization_evaluations"] = len(affected) if changed else 0
                    expected["update_decision_value_writes"] = len(changed_ids) if changed else 0
                elif method == "DIRECT_FACTORED":
                    expected["query_scalar_authorization_evaluations"] = query_count
                elif method == "VERSION_LAZY":
                    stale = sum(i in affected for i in query_ids) if changed else 0
                    expected["revision_writes"] = int(changed)
                    expected["certificate_checks"] = query_count
                    expected["certificate_refreshes"] = stale
                    expected["query_scalar_authorization_evaluations"] = stale
                    expected["query_decision_value_writes"] = sum(i in changed_ids for i in query_ids) if changed else 0
                    expected["group_version_comparisons"] = sum(
                        1 if changed and (required_masks[i] & 1) else required_masks[i].bit_count()
                        for i in query_ids)
                else:
                    expected["bitmap_word_evaluations"] = N // 64 if changed else 0
                    expected["bitmap_group_or_operations"] = 2 * (N // 64) if changed else 0
                    expected["bitmap_word_writes"] = bitmap_changed_words if changed else 0
                    expected["bitmap_changed_bits"] = len(changed_ids) if changed else 0
                    expected["bitmap_query_bit_tests"] = query_count
                self.expected[(dataset_id, profile, method)] = expected
                answer_path = Path("answers") / dataset_id / f"{profile}_{method}.bin"
                answers = self.read("results", answer_path)
                require(ANSWER.size == 9 and len(answers) == query_count * ANSWER.size,
                        f"{answer_path}: incorrect answer count/format")
                for position, (actual_allow, actual_digest) in enumerate(ANSWER.iter_unpack(answers)):
                    document_id = query_ids[position]
                    expected_allow = current[document_id]
                    expected_digest = digests[document_id] if expected_allow else 0
                    require(actual_allow == expected_allow and actual_digest == expected_digest,
                            f"{answer_path}: answer mismatch at position {position}, document {document_id}")
                self.report["totals"]["actual_exported_answer_pairs_compared"] += query_count
                self.report["totals"]["actual_exported_boolean_decisions_compared"] += query_count
                self.report["totals"]["actual_exported_digests_compared"] += query_count
                self.report["totals"]["answer_files"] += 1
            dataset_report["profiles"][profile] = {
                "input_bytes": len(trace), "decoded_records": RECORDS, "update_calls": update_calls,
                "source_writes": int(changed), "queries": query_count, "allow": allowed,
                "deny": query_count - allowed, "payload_words": allowed * 8,
            }
            self.report["totals"]["trace_files"] += 1
            self.report["totals"]["trace_bytes_checked"] += len(trace)
            self.report["totals"]["trace_records_checked"] += RECORDS
        self.report["datasets"].append(dataset_report)
        self.report["totals"]["datasets"] += 1

    def trial_key(self, row, label):
        dataset_id, profile, phase, method = (row[f] for f in ("dataset_id", "profile", "phase", "method"))
        require(dataset_id in self.dataset_labels, f"{label}: unknown dataset")
        k, seed = self.dataset_labels[dataset_id]
        require(integer(row["K"], label) == k and integer(row["seed"], label) == seed, f"{label}: identity mismatch")
        require(profile in PROFILES and method in METHODS, f"{label}: unknown profile/method")
        phase_counts = dict(PHASES)
        require(phase in phase_counts, f"{label}: unknown phase")
        trial = integer(row["trial"], label)
        position = integer(row["method_position"], label)
        require(trial < phase_counts[phase] and position < 4, f"{label}: invalid trial/position")
        return dataset_id, profile, phase, trial, method

    def validate_trials(self):
        expected_keys = {
            (dataset_id, profile, phase, trial, method)
            for dataset_id in self.dataset_labels for profile in PROFILES
            for phase, count in PHASES for trial in range(count) for method in METHODS
        }
        positions = {}
        for filename, extra in (("measurements.csv", MEASUREMENT_FIELDS),
                                ("counters.csv", COUNTER_FIELDS), ("audit.csv", AUDIT_FIELDS)):
            rows = self.rows(filename, KEY_FIELDS + extra)
            seen = set()
            groups = defaultdict(list)
            for row in rows:
                key = self.trial_key(row, filename)
                require(key not in seen, f"{filename}: duplicate trial")
                seen.add(key)
                dataset_id, profile, phase, trial, method = key
                position = integer(row["method_position"], filename)
                groups[key[:-1]].append(position)
                if filename == "measurements.csv":
                    positions[key] = position
                else:
                    require(positions.get(key) == position, f"{filename}: method order differs between CSVs")
                values = {field: integer(row[field], f"{filename}/{field}") for field in extra}
                expected = self.expected[(dataset_id, profile, method)]
                if filename == "measurements.csv":
                    check = {"input_bytes": INPUT_BYTES, "records": RECORDS,
                             "queries": expected["queries"], "update_calls": expected["update_calls"]}
                    self.report["totals"]["measured_rows" if phase == "measured" else "warmup_rows"] += 1
                elif filename == "counters.csv":
                    check = expected
                else:
                    check = {
                        "timed_query_checked": expected["queries"], "counted_query_checked": expected["queries"],
                        "timed_full_state_checked": N, "counted_full_state_checked": N,
                        "timed_mismatches": 0, "counted_mismatches": 0,
                        "exported_answers": expected["queries"] if phase == "measured" and trial == 0 else 0,
                    }
                    for field in ("timed_query_checked", "counted_query_checked", "timed_full_state_checked", "counted_full_state_checked"):
                        self.report["totals"]["reported_" + field] += values[field]
                for field, value in check.items():
                    require(values[field] == value, f"{filename}/{key}/{field}: {values[field]} != {value}")
            require(seen == expected_keys, f"{filename}: incomplete trial grid")
            require(all(sorted(group) == [0, 1, 2, 3] for group in groups.values()),
                    f"{filename}: invalid four-method permutation")
            self.report["totals"][filename.removesuffix(".csv") + "_rows"] = len(rows)

    def validate_setup(self):
        columns = ("dataset_id", "K", "seed", "method", "construction_cpu_ns", "construction_wall_ns",
                   "estimated_owned_capacity_bytes", "initial_full_state_checked")
        rows = self.rows("construction.csv", columns)
        seen = set()
        for row in rows:
            dataset_id, method = row["dataset_id"], row["method"]
            require(dataset_id in self.dataset_labels and method in METHODS, "construction identity differs")
            key = dataset_id, method
            require(key not in seen, "duplicate construction row")
            seen.add(key)
            require((integer(row["K"], "K"), integer(row["seed"], "seed")) == self.dataset_labels[dataset_id],
                    "construction metadata differs")
            for field in columns[4:]:
                value = integer(row[field], field)
                if field == "initial_full_state_checked":
                    require(value == N, "construction did not report complete initial validation")
                elif field == "estimated_owned_capacity_bytes":
                    require(value > 0, "missing construction capacity estimate")
        require(seen == {(d, m) for d in self.dataset_labels for m in METHODS}, "incomplete construction grid")
        self.report["totals"]["construction_rows"] = len(rows)

        columns = ("dataset_id", "K", "seed", "reconstruction_and_source_verification_cpu_ns",
                   "reconstruction_and_source_verification_wall_ns", "docs_source_bytes",
                   "query_source_bytes", "shared_data_estimated_capacity_bytes")
        rows = self.rows("data_preparation.csv", columns)
        seen = set()
        for row in rows:
            dataset_id = row["dataset_id"]
            require(dataset_id in self.dataset_labels and dataset_id not in seen, "preparation coverage differs")
            seen.add(dataset_id)
            require((integer(row["K"], "K"), integer(row["seed"], "seed")) == self.dataset_labels[dataset_id],
                    "preparation metadata differs")
            values = {field: integer(row[field], field) for field in columns[3:]}
            require(values["docs_source_bytes"] == N * DOC.size and values["query_source_bytes"] == N * 4,
                    "preparation source byte count differs")
            require(values["shared_data_estimated_capacity_bytes"] > 0, "missing shared data estimate")
        require(seen == set(self.dataset_labels), "incomplete preparation grid")
        self.report["totals"]["data_preparation_rows"] = len(rows)
        rows = self.rows("clock_calibration.csv", ("sample", "cpu_ns", "wall_ns"))
        samples = [integer(row["sample"], "sample") for row in rows]
        require(len(samples) == 512 and set(samples) == set(range(512)), "calibration coverage differs")
        for row in rows:
            integer(row["cpu_ns"], "calibration CPU")
            integer(row["wall_ns"], "calibration wall")
        self.report["totals"]["clock_calibration_rows"] = len(rows)

    def run(self):
        self.validate_manifest()
        for k in KS:
            for seed in SEEDS:
                self.validate_dataset(k, seed)
        self.validate_trials()
        self.validate_setup()
        status = self.json("results", "status.json")
        require(status.get("complete") is True and status.get("rows") == 2160 and
                status.get("measured_rows") == 1836, "benchmark did not report complete declared execution")
        require(self.report["totals"]["actual_exported_answer_pairs_compared"] == 899964,
                "independent exported-answer coverage differs")
        require(self.report["totals"]["measured_rows"] == 1836 and self.report["totals"]["warmup_rows"] == 324,
                "trial phase coverage differs")
        require(self.report["totals"]["trace_files"] == 27 and self.report["totals"]["answer_files"] == 108,
                "export file coverage differs")
        self.report["status"] = "PASS"
        self.report["input_sha256"] = dict(sorted(self.report["input_sha256"].items()))
        return self.report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path(__file__).resolve().parent.parent / "poc" / "results")
    parser.add_argument("--results", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    validator = Validator(args.source, args.results)
    report_path = args.report.resolve()
    require(not report_path.is_relative_to(validator.source) and not report_path.is_relative_to(validator.results),
            "report must be outside the immutable source and result trees")
    try:
        report = validator.run()
        exit_code = 0
    except (ValidationError, OSError, ValueError, KeyError) as error:
        report = validator.report
        report["status"] = "FAIL"
        report["error"] = str(error)
        exit_code = 1
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: report[key] for key in ("status", "totals", "error") if key in report},
                     ensure_ascii=False, indent=2))
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
