#!/usr/bin/env python3
"""Offline counterfactual analysis of the frozen authorization PoC exports.

Reads existing facts and exported decision vectors only. It does not run the
benchmark, create a vulnerable service, perform requests, or measure availability.
The hypothetical policy is defined as reusing the initial decision vector after
an event. Actual implemented methods are evaluated separately against a freshly
reconstructed oracle. Only analysis reports are written, outside the input tree.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import struct
from datetime import datetime, timezone
from pathlib import Path


N = 65536
KS = (64, 1024, 16384)
SEEDS = (1729, 2718, 31415)
EVENTS = ("SHARED_REVOKE", "LOCAL_DENY", "UNUSED_REVOKE", "NOOP")
METHODS = ("EAGER_INDEXED", "DIRECT_FACTORED", "VERSION_LAZY")
DOC = struct.Struct("<BBB8Q")
ID = struct.Struct("<I")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def groups(mask):
    return frozenset(group for group in range(8) if mask & (1 << group))


def current_decisions(facts, membership, denied_document=None):
    """Independent evaluation from fact fields, without stored expected vectors."""
    memberships = groups(membership)
    decisions = bytearray(len(facts))
    for document_id, (acl, direct, deny) in enumerate(facts):
        if deny or document_id == denied_document:
            decisions[document_id] = 0
        elif direct:
            decisions[document_id] = 1
        else:
            decisions[document_id] = int(bool(groups(acl).intersection(memberships)))
    return bytes(decisions)


def exact_ids_sha256(ids):
    """Hash the sorted exact set, encoded as concatenated little-endian uint32."""
    digest = hashlib.sha256()
    for document_id in ids:
        digest.update(ID.pack(document_id))
    return digest.hexdigest()


def compare(actual, oracle):
    require(len(actual) == len(oracle), "decision vector length mismatch")
    require(set(actual) <= {0, 1}, "decision vector contains a non-Boolean value")
    false_allow = [i for i, (a, o) in enumerate(zip(actual, oracle)) if a == 1 and o == 0]
    false_deny = [i for i, (a, o) in enumerate(zip(actual, oracle)) if a == 0 and o == 1]
    all_differences = sorted(false_allow + false_deny)
    return {
        "decisions_compared": len(actual),
        "false_allow": len(false_allow),
        "false_deny": len(false_deny),
        "all_disagreements": len(all_differences),
        "false_allow_ids_sha256": exact_ids_sha256(false_allow),
        "false_deny_ids_sha256": exact_ids_sha256(false_deny),
        "all_disagreement_ids_sha256": exact_ids_sha256(all_differences),
        "first_false_allow_ids": false_allow[:3],
        "first_false_deny_ids": false_deny[:3],
    }


def run(results):
    hashes = {}

    def read(relative):
        path = results / relative
        require(path.resolve().is_relative_to(results), "input path escaped results tree")
        raw = path.read_bytes()
        hashes[relative.as_posix()] = hashlib.sha256(raw).hexdigest()
        return raw

    def read_json(relative):
        return json.loads(read(relative))

    manifest = read_json(Path("manifest.json"))
    require(manifest["N"] == N, "unexpected N in frozen experiment")
    expected_ids = {f"k{k}_s{seed}" for k in KS for seed in SEEDS}
    manifest_ids = [item["id"] for item in manifest["datasets"]]
    require(len(manifest_ids) == 9 and set(manifest_ids) == expected_ids,
            "expected exactly the nine original datasets")
    rows = []
    csv_rows = []
    reference_disagreements = 0
    before_reference_decisions = 0
    after_reference_decisions = 0
    for dataset_id in sorted(expected_ids):
        prefix = Path("datasets") / dataset_id
        meta = read_json(prefix / "meta.json")
        require(meta["id"] == dataset_id and meta["N"] == N,
                f"{dataset_id}: inconsistent identity or document count")
        require(dataset_id == f"k{meta['K']}_s{meta['seed']}", "inconsistent K/seed labels")
        require(meta["initial_membership"] == 131, "unexpected initial membership")
        raw = read(prefix / "docs.bin")
        require(DOC.size == 67 and len(raw) == N * DOC.size,
                f"{dataset_id}: malformed fact records")
        facts = [record[:3] for record in DOC.iter_unpack(raw)]
        require(all(direct in (0, 1) and deny in (0, 1) for _, direct, deny in facts),
                f"{dataset_id}: non-Boolean local fact")
        initial_membership = meta["initial_membership"]
        before_oracle = current_decisions(facts, initial_membership)
        before_export = read(prefix / "before_expected.u8")
        before_check = compare(before_export, before_oracle)
        reference_disagreements += before_check["all_disagreements"]
        before_reference_decisions += N
        query_bytes = read(prefix / "queries_q64.u32le")
        require(len(query_bytes) == 64 * ID.size, "Q64 trace has incorrect length")
        query_ids = [item[0] for item in ID.iter_unpack(query_bytes)]
        require(len(set(query_ids)) == 64 and all(0 <= i < N for i in query_ids),
                "Q64 trace has invalid or duplicate identifiers")

        for event in EVENTS:
            membership = initial_membership
            denied_document = None
            if event == "SHARED_REVOKE":
                membership &= ~(1 << 0)
            elif event == "UNUSED_REVOKE":
                membership &= ~(1 << 7)
            elif event == "LOCAL_DENY":
                denied_document = 0

            oracle = current_decisions(facts, membership, denied_document)
            event_prefix = prefix / "events" / event
            expected_export = read(event_prefix / "after_expected.u8")
            after_check = compare(expected_export, oracle)
            reference_disagreements += after_check["all_disagreements"]
            after_reference_decisions += N
            # This policy exists only as a mathematical transformation of bytes.
            # It is not a fourth runtime or a performed document read.
            hypothetical = compare(before_oracle, oracle)
            hypothetical["q64_false_allow"] = sum(
                before_oracle[i] == 1 and oracle[i] == 0 for i in query_ids)
            hypothetical["q64_false_deny"] = sum(
                before_oracle[i] == 0 and oracle[i] == 1 for i in query_ids)
            actual_vectors = {}
            methods = {}
            for method in METHODS:
                actual = read(event_prefix / f"after_{method}.u8")
                actual_vectors[method] = actual
                methods[method] = compare(actual, oracle)

            example_ids = sorted(set(hypothetical["first_false_allow_ids"] +
                                     hypothetical["first_false_deny_ids"])) or [0]
            examples = []
            for document_id in example_ids[:3]:
                acl, direct, deny = facts[document_id]
                examples.append({
                    "document_id": document_id,
                    "initial_facts": {
                        "acl_mask": acl, "acl_groups": sorted(groups(acl)),
                        "direct_grant": direct, "local_deny": deny,
                        "membership_mask": initial_membership,
                        "membership_groups": sorted(groups(initial_membership)),
                    },
                    "current_facts": {
                        "acl_mask": acl, "acl_groups": sorted(groups(acl)),
                        "direct_grant": direct,
                        "local_deny": int(bool(deny or document_id == denied_document)),
                        "membership_mask": membership,
                        "membership_groups": sorted(groups(membership)),
                    },
                    "historical_decision": before_oracle[document_id],
                    "hypothetical_reused_decision": before_oracle[document_id],
                    "current_oracle_decision": oracle[document_id],
                    "actual_method_decisions": {
                        method: actual_vectors[method][document_id] for method in METHODS
                    },
                    "role": "counterexample" if before_oracle[document_id] != oracle[document_id]
                            else "control_without_disagreement",
                })

            rows.append({
                "dataset": dataset_id, "N": N, "K": meta["K"], "seed": meta["seed"],
                "event": event,
                "initial_oracle_sha256": hashlib.sha256(before_oracle).hexdigest(),
                "current_oracle_sha256": hashlib.sha256(oracle).hexdigest(),
                "reference_export_checks": {"before": before_check, "after": after_check},
                "hypothetical_unvalidated_history": hypothetical,
                "actual_methods": methods,
                "examples": examples,
            })
            csv_row = {
                "dataset": dataset_id, "N": N, "K": meta["K"], "seed": meta["seed"],
                "event": event,
                "hypothetical_false_allow": hypothetical["false_allow"],
                "hypothetical_false_deny": hypothetical["false_deny"],
                "hypothetical_false_allow_ids_sha256": hypothetical["false_allow_ids_sha256"],
                "hypothetical_false_deny_ids_sha256": hypothetical["false_deny_ids_sha256"],
                "hypothetical_q64_false_allow": hypothetical["q64_false_allow"],
                "hypothetical_q64_false_deny": hypothetical["q64_false_deny"],
                "reference_before_disagreements": before_check["all_disagreements"],
                "reference_after_disagreements": after_check["all_disagreements"],
            }
            for method in METHODS:
                for field in ("false_allow", "false_deny", "all_disagreements"):
                    csv_row[f"{method}_{field}"] = methods[method][field]
            csv_rows.append(csv_row)

    totals = {
        "datasets": len(expected_ids),
        "event_states": len(rows),
        "before_reference_decisions_compared": before_reference_decisions,
        "after_reference_decisions_compared": after_reference_decisions,
        "reference_disagreements": reference_disagreements,
        "counterfactual_decisions_compared": sum(
            row["hypothetical_unvalidated_history"]["decisions_compared"] for row in rows),
        "counterfactual_false_allow": sum(
            row["hypothetical_unvalidated_history"]["false_allow"] for row in rows),
        "counterfactual_false_deny": sum(
            row["hypothetical_unvalidated_history"]["false_deny"] for row in rows),
        "actual_method_decisions_compared": sum(
            row["actual_methods"][method]["decisions_compared"] for row in rows for method in METHODS),
        "actual_method_false_allow": sum(
            row["actual_methods"][method]["false_allow"] for row in rows for method in METHODS),
        "actual_method_false_deny": sum(
            row["actual_methods"][method]["false_deny"] for row in rows for method in METHODS),
    }
    status = "PASS" if not (totals["reference_disagreements"] or
                            totals["actual_method_false_allow"] or
                            totals["actual_method_false_deny"]) else "FAIL"
    report = {
        "schema": "offline-stale-decision-witness-v1",
        "status": status,
        "analysis_kind": "new_counterfactual_analysis_of_existing_exports",
        "analysis_date": datetime.now(timezone.utc).date().isoformat(),
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "original_experiment_date": "2026-12-10",
        "analyzer_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "hypothetical_policy": "For every document after an event, reuse the initial oracle decision without checking current facts or versions.",
        "oracle": "Local deny overrides direct grant; otherwise a direct grant or intersection of current memberships and document ACL grants access.",
        "independence": "Both initial and current decisions are reconstructed from docs.bin and the declared event. Stored before_expected/after_expected vectors are checks, not inputs to the oracle. K does not determine the computed mismatch counts.",
        "difference_set_encoding": "Sorted unique document identifiers, concatenated as uint32 little-endian, then SHA-256. The empty set hashes the empty byte string.",
        "meaning_of_PASS": "All checked reference and actual-method decision vectors match the independently reconstructed oracle; the hypothetical history-only policy is reported separately.",
        "limitations": [
            "No vulnerable cache runtime or external service was created or exercised.",
            "Counterfactual false allows are invalid reused decisions, not observed unauthorized reads or disclosures.",
            "Counts aggregate dataset/event instances, not unique real documents, users, or incidents.",
            "Only Boolean decision exports are checked here; the original independent validator checks payload digests, traces, and execution coverage.",
            "No network, queue, availability, attack cost, concurrent interleaving, DoS, or DDoS was measured.",
        ],
        "totals": totals,
        "input_sha256": dict(sorted(hashes.items())),
        "states": rows,
    }
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=list(csv_rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(csv_rows)
    return report, buffer.getvalue()


def main():
    script_directory = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, default=script_directory.parent / "poc" / "results")
    parser.add_argument("--out", type=Path, default=script_directory)
    args = parser.parse_args()
    results = args.results.resolve()
    output = args.out.resolve()
    require(not output.is_relative_to(results), "output directory must be outside the input tree")
    report, summary = run(results)
    output.mkdir(parents=True, exist_ok=True)
    (output / "stale_analysis.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (output / "stale_summary.csv").write_text(summary, encoding="utf-8")
    print(json.dumps({"status": report["status"], "totals": report["totals"]},
                     ensure_ascii=False, indent=2))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
