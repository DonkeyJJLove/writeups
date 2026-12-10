#!/usr/bin/env python3
"""Independent, standard-library-only replay of the frozen local PoC exports.

This program does not invoke the benchmark. It reads exported initial facts,
constructs the authorization oracle independently, compares every exported
result, and checks the raw measurement/counter/audit coverage and semantics.
The default requires the entire protocol. --allow-partial is for a smoke run.
"""

from __future__ import annotations

import argparse
import array
import csv
import hashlib
import io
import json
import struct
import sys
from collections import Counter
from pathlib import Path


N = 65536
KS = (64, 1024, 16384)
SEEDS = (1729, 2718, 31415)
METHODS = ("EAGER_INDEXED", "DIRECT_FACTORED", "VERSION_LAZY")
EVENTS = ("SHARED_REVOKE", "LOCAL_DENY", "UNUSED_REVOKE", "NOOP")
COUNTERS = (
    "source_writes", "revision_writes", "dependency_edges_visited",
    "authorization_evaluations", "decision_value_writes",
    "certificate_refreshes", "certificate_checks", "group_version_comparisons",
    "queries", "allow", "deny", "payload_words",
)
DOC = struct.Struct("<BBB8Q")
PHASES = (("warmup", 3), ("measured", 17))


class ValidationError(Exception):
    pass


def require(condition, message):
    if not condition:
        raise ValidationError(message)


def scalar_allow(acl, direct, deny, membership):
    """Use explicit per-group predicates, independently of the C++ evaluator."""
    if deny:
        return 0
    if direct:
        return 1
    for group in range(8):
        if (acl >> group) & 1:
            if (membership >> group) & 1:
                return 1
    return 0


def little_array(data, typecode, width, label):
    require(len(data) % width == 0, f"{label}: truncated element")
    result = array.array(typecode)
    require(result.itemsize == width, f"unsupported array width for {typecode}")
    result.frombytes(data)
    if sys.byteorder != "little":
        result.byteswap()
    return result


def equal_elements(actual, expected, label):
    require(len(actual) == len(expected), f"{label}: wrong element count")
    if actual != expected:
        for index, (a, e) in enumerate(zip(actual, expected)):
            if a != e:
                raise ValidationError(f"{label}: document {index}: {a} != {e}")
        raise ValidationError(f"{label}: incompatible element representations")


class Validator:
    def __init__(self, output, allow_partial):
        self.output = output.resolve()
        self.allow_partial = allow_partial
        self.report = {
            "schema": "independent-validation-v1",
            "status": "INCOMPLETE",
            "mode": "partial" if allow_partial else "complete",
            "N": N,
            "protocol_dataset_count": 9,
            "protocol_event_state_count": 36,
            "python_version": sys.version,
            "validator_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "datasets": [],
            "files_sha256": {},
            "totals": Counter(),
        }
        self.expected = {}
        self.expected_init = {}
        self.payload_by_seed = {}
        self.dependents_by_seed = {}

    def read(self, relative):
        path = self.output / relative
        raw = path.read_bytes()
        self.report["files_sha256"][str(relative)] = hashlib.sha256(raw).hexdigest()
        return raw

    def read_json(self, relative):
        return json.loads(self.read(relative))

    def read_csv(self, relative):
        text = self.read(relative).decode("utf-8-sig")
        reader = csv.DictReader(io.StringIO(text))
        require(reader.fieldnames is not None, f"{relative}: no header")
        require(len(reader.fieldnames) == len(set(reader.fieldnames)),
                f"{relative}: duplicate column")
        rows = list(reader)
        require(all(None not in row for row in rows), f"{relative}: extra fields")
        return rows

    def run(self):
        manifest = self.read_json(Path("manifest.json"))
        require(manifest["N"] == N, "manifest N does not match frozen protocol")
        require(tuple(manifest["ks"]) == KS, "manifest K values changed")
        require(tuple(manifest["seeds"]) == SEEDS, "manifest seeds changed")
        require(tuple(manifest["methods"]) == METHODS, "manifest methods changed")
        require(tuple(manifest["events"]) == EVENTS, "manifest events changed")
        require(manifest["warmup_trials"] == 3, "warmup count changed")
        require(manifest["measured_trials"] == 17, "measurement count changed")
        require(manifest["query_counts"] == [0, 64, N], "query counts changed")
        require(manifest["address_limit_bytes"] == 256 * 1024 * 1024,
                "address-space limit changed")
        require(manifest["wall_limit_seconds"] == 180, "process time limit changed")
        entries = manifest["datasets"]
        require(isinstance(entries, list), "manifest datasets must be an array")
        indexed = {entry["id"]: entry for entry in entries}
        require(len(indexed) == len(entries), "duplicate manifest dataset")
        all_ids = [f"k{k}_s{seed}" for k in KS for seed in SEEDS]
        require(set(indexed) <= set(all_ids), "unknown manifest dataset")
        selected = [name for name in all_ids
                    if (self.output / "datasets" / name / "meta.json").is_file()]
        require(selected, "no exported dataset")
        if not self.allow_partial:
            require(selected == all_ids, "complete validation requires all 9 datasets")
        self.report["selected_dataset_ids"] = selected
        for name in selected:
            require(name in indexed, f"{name}: absent from manifest")
            self.validate_dataset(name, indexed[name])
        for seed, by_k in self.dependents_by_seed.items():
            ordered = sorted(by_k)
            for smaller, larger in zip(ordered, ordered[1:]):
                require(set(by_k[smaller]) <= set(by_k[larger]),
                        f"seed {seed}: dependent selections are not nested")
        self.validate_csv(selected)
        status = self.read_json(Path("status.json"))
        require(status["complete"] is True, "C++ run did not complete successfully")
        require(status["completed_rows"] == self.report["totals"]["measurement_rows"],
                "completion status row count")
        require(status["measured_rows"] == self.report["totals"]["measured_rows"],
                "completion status measured count")
        self.report["status"] = "PASS_PARTIAL" if self.allow_partial else "PASS"
        self.report["limitations"] = [
            "Replays exported full-state outputs; it does not rerun timed C++ trials.",
            "All per-trial comparisons are checked through their exact audit counts "
            "and the separately reviewed C++ verification path.",
            "CPU and wall times are observations, not correctness proofs or attack costs.",
        ]
        return self.report

    def validate_dataset(self, name, entry):
        prefix = Path("datasets") / name
        meta = self.read_json(prefix / "meta.json")
        k, seed = meta["K"], meta["seed"]
        require(name == f"k{k}_s{seed}", f"{name}: identity mismatch")
        require(k in KS and seed in SEEDS and meta["N"] == N,
                f"{name}: dataset outside frozen protocol")
        require(meta["id"] == name and meta["initial_membership"] == 131,
                f"{name}: incorrect initial state")
        for field in ("id", "N", "K", "seed"):
            require(entry[field] == meta[field], f"{name}: manifest/meta {field}")
        require(entry["path"] == str(prefix), f"{name}: unexpected manifest path")

        raw = self.read(prefix / "docs.bin")
        require(DOC.size == 67 and len(raw) == N * DOC.size,
                f"{name}: expected N little-endian 67-byte document records")
        acl, direct, deny = bytearray(N), bytearray(N), bytearray(N)
        xor_payload = array.array("Q", [0]) * N
        payload_hash = hashlib.sha256()
        for doc, values in enumerate(DOC.iter_unpack(raw)):
            acl[doc], direct[doc], deny[doc] = values[:3]
            require(direct[doc] in (0, 1) and deny[doc] in (0, 1),
                    f"{name}: non-Boolean local fact at {doc}")
            digest = 0
            for word in values[3:]:
                digest ^= word
            xor_payload[doc] = digest
            offset = doc * DOC.size + 3
            payload_hash.update(raw[offset:offset + 64])
        digest_hash = payload_hash.hexdigest()
        if seed in self.payload_by_seed:
            require(self.payload_by_seed[seed] == digest_hash,
                    f"seed {seed}: payload depends on K")
        self.payload_by_seed[seed] = digest_hash

        dependent = list(little_array(self.read(prefix / "dependent_ids.u32le"),
                                      "I", 4, name + " dependent IDs"))
        require(len(dependent) == k and len(set(dependent)) == k,
                f"{name}: dependent IDs must be K distinct documents")
        require(all(0 <= doc < N for doc in dependent) and dependent[0] == 0,
                f"{name}: invalid dependent IDs or doc0 placement")
        self.dependents_by_seed.setdefault(seed, {})[k] = dependent
        dependent_set = set(dependent)
        for rank, doc in enumerate(dependent):
            expected = ((1, 0, 0) if rank < k // 2 else
                        (3, 0, 0) if rank < 3 * k // 4 else
                        (1, 1, 0) if rank < 7 * k // 8 else (1, 0, 1))
            require((acl[doc], direct[doc], deny[doc]) == expected,
                    f"{name}: class mismatch at dependent rank {rank}")
        for doc in range(N):
            if doc not in dependent_set:
                require((acl[doc] & 129) == 0,
                        f"{name}: unrelated document {doc} uses group0 or group7")

        q64 = list(little_array(self.read(prefix / "queries_q64.u32le"),
                                "I", 4, name + " Q64"))
        qn = list(little_array(self.read(prefix / "queries_qN.u32le"),
                               "I", 4, name + " QN"))
        require(len(q64) == 64 and len(set(q64)) == 64,
                f"{name}: Q64 must contain 64 distinct IDs")
        require(all(doc in dependent_set for doc in q64[:32]),
                f"{name}: Q64 first half must be dependent")
        require(all(0 <= doc < N and doc not in dependent_set for doc in q64[32:]),
                f"{name}: Q64 second half must be unrelated")
        require(len(qn) == N and set(qn) == set(range(N)),
                f"{name}: QN must be a complete permutation")
        traces = {0: [], 64: q64, N: qn}

        before = bytes(scalar_allow(acl[d], direct[d], deny[d], 131)
                       for d in range(N))
        equal_elements(self.read(prefix / "before_expected.u8"), before,
                       name + " initial reference")
        before_digests = array.array("Q", (xor_payload[d] if before[d] else 0
                                           for d in range(N)))
        equal_elements(little_array(self.read(prefix / "before_expected.digest.u64le"),
                                    "Q", 8, name + " initial reference digests"),
                       before_digests, name + " initial reference digests")
        require(sum(before[d] for d in dependent) == 7 * k // 8,
                f"{name}: initial dependent allow count")
        self.report["totals"]["independent_scalar_evaluations"] += N
        self.report["totals"]["reference_decisions_compared"] += N
        self.report["totals"]["reference_digests_compared"] += N
        dataset_report = {"id": name, "K": k, "seed": seed,
                          "payload_sha256": digest_hash, "events": []}
        self.report["datasets"].append(dataset_report)
        initial_required_masks = [0 if direct[d] or deny[d] else acl[d]
                                  for d in range(N)]
        for method in METHODS:
            self.expected_init[(name, method)] = {
                "initial_authorization_evaluations": 0 if method == "DIRECT_FACTORED" else N,
                "index_entries": (sum(mask.bit_count() for mask in initial_required_masks)
                                  if method == "EAGER_INDEXED" else 0),
                "certificate_count": N if method == "VERSION_LAZY" else 0,
            }

        for event in EVENTS:
            membership = 130 if event == "SHARED_REVOKE" else (
                3 if event == "UNUSED_REVOKE" else 131)
            after = bytes(scalar_allow(acl[d], direct[d],
                                       1 if event == "LOCAL_DENY" and d == 0 else deny[d],
                                       membership) for d in range(N))
            expected_changed = (set(dependent[:k // 2]) if event == "SHARED_REVOKE"
                                else {0} if event == "LOCAL_DENY" else set())
            changed = {d for d in range(N) if before[d] != after[d]}
            require(changed == expected_changed, f"{name}/{event}: changed set")
            digests = array.array("Q", (xor_payload[d] if after[d] else 0
                                        for d in range(N)))
            ep = prefix / "events" / event
            equal_elements(self.read(ep / "after_expected.u8"), after,
                           f"{name}/{event} reference decisions")
            equal_elements(little_array(self.read(ep / "after_expected.digest.u64le"),
                                        "Q", 8, f"{name}/{event} reference digests"),
                           digests, f"{name}/{event} reference digests")
            event_report = {"event": event, "U": int(event != "NOOP"),
                            "K_event": k if event == "SHARED_REVOKE" else 0,
                            "L": len(changed), "traces": {}}
            self.report["totals"]["independent_scalar_evaluations"] += N
            self.report["totals"]["reference_decisions_compared"] += N
            self.report["totals"]["reference_digests_compared"] += N
            self.report["totals"]["event_states"] += 1

            for q, ids in traces.items():
                allowed = sum(after[d] for d in ids)
                stale = [d for d in ids if
                         (event == "LOCAL_DENY" and d == 0) or
                         (event == "SHARED_REVOKE" and initial_required_masks[d] & 1)]
                comparisons = sum(
                    0 if event == "LOCAL_DENY" and d == 0 else
                    1 if event == "SHARED_REVOKE" and initial_required_masks[d] & 1
                    else initial_required_masks[d].bit_count() for d in ids)
                result_xor = 0
                for d in ids:
                    result_xor ^= digests[d]
                summary = {"queries": q, "allow": allowed, "deny": q - allowed,
                           "payload_words": 8 * allowed,
                           "xor_of_returned_digests": result_xor}
                event_report["traces"][str(q)] = summary
                for method in METHODS:
                    update = dict.fromkeys(COUNTERS, 0)
                    query = dict.fromkeys(COUNTERS, 0)
                    update["source_writes"] = int(event != "NOOP")
                    if method == "EAGER_INDEXED":
                        update["dependency_edges_visited"] = (
                            3 * k // 4 if event == "SHARED_REVOKE" else 0)
                        update["authorization_evaluations"] = (
                            3 * k // 4 if event == "SHARED_REVOKE" else
                            1 if event == "LOCAL_DENY" else 0)
                        update["decision_value_writes"] = len(changed)
                    if method == "VERSION_LAZY":
                        update["revision_writes"] = int(event != "NOOP")
                        query["certificate_checks"] = q
                        query["group_version_comparisons"] = comparisons
                        query["certificate_refreshes"] = len(stale)
                        query["authorization_evaluations"] = len(stale)
                        query["decision_value_writes"] = sum(d in changed for d in ids)
                    if method == "DIRECT_FACTORED":
                        query["authorization_evaluations"] = q
                    for counter in ("queries", "allow", "deny", "payload_words"):
                        query[counter] = summary[counter]
                    self.expected[(name, event, q, method)] = {
                        "U": event_report["U"], "K_event": event_report["K_event"],
                        "L": event_report["L"], "update": update, "query": query,
                    }

            for method in METHODS:
                actual = self.read(ep / f"after_{method}.u8")
                actual_digests = little_array(
                    self.read(ep / f"after_{method}.digest.u64le"), "Q", 8,
                    f"{name}/{event}/{method} actual digests")
                equal_elements(actual, after, f"{name}/{event}/{method} decisions")
                equal_elements(actual_digests, digests,
                               f"{name}/{event}/{method} digests")
                self.report["totals"]["actual_method_decisions_compared"] += N
                self.report["totals"]["actual_method_digests_compared"] += N
                for ids in traces.values():
                    for d in ids:
                        require(actual[d] == after[d] and actual_digests[d] == digests[d],
                                f"{name}/{event}/{method}: query document {d}")
                    self.report["totals"]["exported_trace_queries_compared"] += len(ids)
            dataset_report["events"].append(event_report)
        self.report["totals"]["datasets"] += 1

    @staticmethod
    def key(row):
        return (row["dataset_id"], row["event"], int(row["Q"]),
                row["phase"], int(row["trial"]), row["method"])

    def validate_csv(self, selected):
        expected_keys = {
            (name, event, q, phase, trial, method)
            for name in selected for event in EVENTS for q in (0, 64, N)
            for phase, trials in PHASES for trial in range(trials)
            for method in METHODS
        }
        measurement_rows = self.read_csv(Path("measurements.csv"))
        measurements, positions = {}, {}
        for row in measurement_rows:
            key = self.key(row)
            require(key not in measurements, f"duplicate measurement {key}")
            require(key in expected_keys, f"unexpected measurement {key}")
            name, event, q, phase, trial, method = key
            expected = self.expected[(name, event, q, method)]
            require(name == f"k{int(row['K'])}_s{int(row['seed'])}",
                    f"measurement identity mismatch {key}")
            for field in ("U", "K_event", "L"):
                require(int(row[field]) == expected[field], f"{key}: {field}")
            for clock in ("cpu", "wall"):
                for scope in ("reset", "update", "query", "horizon"):
                    require(int(row[f"{scope}_{clock}_ns"]) >= 0,
                            f"{key}: negative {scope} {clock}")
                require(int(row[f"horizon_{clock}_ns"]) ==
                        int(row[f"update_{clock}_ns"]) + int(row[f"query_{clock}_ns"]),
                        f"{key}: horizon must equal update + query")
                if q == 0:
                    require(int(row[f"query_{clock}_ns"]) == 0, f"{key}: Q0 time")
            position = int(row["method_position"])
            require(position in (0, 1, 2), f"{key}: invalid method position")
            positions.setdefault(key[:-1], []).append(position)
            measurements[key] = row
        require(set(measurements) == expected_keys, "missing measurement configurations")
        require(all(sorted(p) == [0, 1, 2] for p in positions.values()),
                "method positions do not form a permutation")

        counter_rows = self.read_csv(Path("counters.csv"))
        counters_seen = set()
        for row in counter_rows:
            key = self.key(row)
            scope = row["scope"]
            require(key in measurements and scope in ("update", "query"),
                    f"unexpected counter row {key}/{scope}")
            require((key, scope) not in counters_seen, f"duplicate counter {key}/{scope}")
            counters_seen.add((key, scope))
            for field in ("K", "seed", "method_position"):
                require(row[field] == measurements[key][field],
                        f"{key}/{scope}: counter identity {field}")
            name, event, q, _, _, method = key
            expected = self.expected[(name, event, q, method)][scope]
            for counter in COUNTERS:
                require(int(row[counter]) == expected[counter],
                        f"{key}/{scope}/{counter}: {row[counter]} != {expected[counter]}")
        require(len(counters_seen) == 2 * len(expected_keys), "missing counter rows")

        audits = self.read_csv(Path("audit.csv"))
        audit_seen = set()
        for row in audits:
            key = self.key(row)
            require(key in measurements and key not in audit_seen,
                    f"unexpected/duplicate audit {key}")
            audit_seen.add(key)
            for field in ("K", "seed", "method_position"):
                require(row[field] == measurements[key][field],
                        f"{key}: audit identity {field}")
            q, method = key[2], key[-1]
            for field in ("timed_checked", "counted_checked"):
                require(int(row[field]) == q, f"{key}: wrong {field}")
                self.report["totals"]["cpp_" + field] += q
            for field in ("timed_mismatches", "counted_mismatches",
                          "eager_materialized_mismatches",
                          "counted_eager_materialized_mismatches"):
                require(int(row[field]) == 0, f"{key}: {field} not zero")
            for field in ("eager_materialized_checked",
                          "counted_eager_materialized_checked"):
                expected = N if method == "EAGER_INDEXED" else 0
                require(int(row[field]) == expected, f"{key}: wrong {field}")
                self.report["totals"]["cpp_" + field] += expected
        require(audit_seen == expected_keys, "missing audit rows")
        self.report["totals"]["measurement_rows"] = len(measurements)
        self.report["totals"]["measured_rows"] = sum(key[3] == "measured" for key in measurements)
        self.report["totals"]["warmup_rows"] = sum(key[3] == "warmup" for key in measurements)
        self.report["totals"]["counter_rows"] = len(counter_rows)
        self.report["totals"]["audit_rows"] = len(audits)

        reference_rows = self.read_csv(Path("reference.csv"))
        reference_seen = set()
        for row in reference_rows:
            name, event = row["dataset_id"], row["event"]
            key = (name, event)
            require(name in selected and event in EVENTS and key not in reference_seen,
                    f"unexpected/duplicate reference row {key}")
            reference_seen.add(key)
            require(name == f"k{int(row['K'])}_s{int(row['seed'])}",
                    f"{key}: reference identity")
            expected = self.expected[(name, event, 0, "EAGER_INDEXED")]
            for field in ("U", "K_event", "L"):
                require(int(row[field]) == expected[field], f"{key}: reference {field}")
            require(int(row["before_checked"]) == N and int(row["after_checked"]) == N,
                    f"{key}: incomplete reference verification")
            require(int(row["changed_set_mismatches"]) == 0,
                    f"{key}: reference changed-set mismatch")
            for field in ("reference_cpu_ns", "reference_wall_ns"):
                require(int(row[field]) >= 0, f"{key}: negative reference time")
        require(len(reference_seen) == len(selected) * 4, "missing reference rows")
        self.report["totals"]["reference_rows"] = len(reference_seen)

        init_rows = self.read_csv(Path("init.csv"))
        init_seen = set()
        for row in init_rows:
            key = (row["dataset_id"], row["method"])
            require(key in {(d, m) for d in selected for m in METHODS}
                    and key not in init_seen, f"unexpected/duplicate init {key}")
            init_seen.add(key)
            for field in ("construction_cpu_ns", "construction_wall_ns",
                          "estimated_owned_capacity_bytes"):
                require(int(row[field]) >= 0, f"{key}: invalid {field}")
            require(row["dataset_id"] == f"k{int(row['K'])}_s{int(row['seed'])}",
                    f"{key}: initialization identity")
            for field, expected in self.expected_init[key].items():
                require(int(row[field]) == expected, f"{key}: initialization {field}")
        require(len(init_seen) == len(selected) * 3, "missing initialization rows")
        self.report["totals"]["initialization_rows"] = len(init_rows)

        data_init = self.read_csv(Path("data_init.csv"))
        data_seen = set()
        for row in data_init:
            name = row["dataset_id"]
            require(name in selected and name not in data_seen,
                    f"unexpected/duplicate data initialization {name}")
            data_seen.add(name)
            require(name == f"k{int(row['K'])}_s{int(row['seed'])}",
                    f"{name}: data initialization identity")
            for field in ("generation_cpu_ns", "generation_wall_ns", "export_cpu_ns",
                          "export_wall_ns", "estimated_capacity_bytes"):
                require(int(row[field]) >= 0, f"{name}: invalid {field}")
        require(data_seen == set(selected), "missing data initialization rows")

        calibration = self.read_csv(Path("clock_calibration.csv"))
        require(len(calibration) == 512, "clock calibration requires 512 wrappers")
        require({int(row["sample"]) for row in calibration} == set(range(512)),
                "clock calibration sample IDs")
        for row in calibration:
            require(int(row["cpu_ns"]) >= 0 and int(row["wall_ns"]) >= 0,
                    "negative clock calibration duration")
        self.report["totals"]["clock_calibration_rows"] = len(calibration)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True,
                        help="directory containing manifest.json and exported datasets")
    parser.add_argument("--report", type=Path,
                        help="default: OUTPUT/validation_report.json")
    parser.add_argument("--allow-partial", action="store_true",
                        help="permit a protocol subset; result is labelled PASS_PARTIAL")
    args = parser.parse_args()
    validator = Validator(args.output, args.allow_partial)
    try:
        report = validator.run()
        status = 0
    except (ValidationError, OSError, ValueError, KeyError, TypeError, struct.error) as error:
        report = validator.report
        report["status"] = "FAIL"
        report["error"] = f"{type(error).__name__}: {error}"
        status = 1
    report_path = args.report or args.output / "validation_report.json"
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                           encoding="utf-8")
    print(json.dumps({"status": report["status"], "report": str(report_path),
                      "totals": dict(report["totals"]), "error": report.get("error")},
                     ensure_ascii=False))
    return status


if __name__ == "__main__":
    sys.exit(main())
