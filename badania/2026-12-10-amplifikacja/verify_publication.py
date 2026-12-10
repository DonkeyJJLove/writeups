#!/usr/bin/env python3
"""Verify the complete published evidence chain without changing source data.

This verifies existing exports; it does not rerun timed C++ trials or exercise
any service. Use the supplied runners separately for new fixed benchmark runs.
Only Python's standard library is needed. The output directory must be new.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urlsplit


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_original(root):
    source = root / "poc"
    manifest = source / "SHA256SUMS"
    entries = []
    for line in manifest.read_text(encoding="utf-8").splitlines():
        expected, name = line.split("  ", 1)
        file = (source / name).resolve()
        require(file.is_relative_to(source.resolve()), "Manifest path escapes poc/")
        require(file.is_file(), f"Missing source: {name}")
        actual = sha256(file)
        require(actual == expected, f"SHA-256 mismatch: {name}")
        entries.append(name)
    require(len(entries) == 384 and len(set(entries)) == 384,
            "Expected 384 unique original manifest entries")
    return {"status": "PASS", "manifest_entries_checked": len(entries),
            "manifest_sha256": sha256(manifest)}


def verify_links(root):
    # Historical documents in poc/ are preserved byte-for-byte; this gate
    # covers the new publication and new proof, whose links are maintained here.
    checked = 0
    for path in (root / "README.md", root / "dowody" / "dowod_stale.md",
                 root / "optymalizacja" / "PROTOKOL_I_DOWOD.md",
                 root / "optymalizacja" / "ENGINE.md"):
        text = path.read_text(encoding="utf-8")
        for target in re.findall(r"!?\[[^\]]*\]\(([^\s)]+)\)", text):
            parsed = urlsplit(target)
            if parsed.scheme or target.startswith("#"):
                continue
            resolved = (path.parent / unquote(parsed.path)).resolve()
            require(resolved.is_relative_to(root.resolve()),
                    f"Publication link escapes project: {path.name}: {target}")
            require(resolved.exists(), f"Broken link: {path.name}: {target}")
            checked += 1
    return {"status": "PASS", "local_links_checked": checked}


def verify_equal_byte_chain(root):
    extension = root / "optymalizacja"
    frozen = read_json(extension / "proof_receipt.json")
    before = read_json(extension / "pre_run_receipt.json")
    after = read_json(extension / "execution_receipt.json")
    checked = 0
    for key in ("proof", "benchmark", "original_engine"):
        entry = before[key]
        path = (extension / entry["file"]).resolve()
        require(path.is_relative_to(root), "Version receipt escapes publication")
        require(sha256(path) == entry["sha256"], f"Pre-run hash differs: {key}")
        checked += 1
    require(sha256(extension / "run_byte_benchmark.py") == before["runner_sha256"],
            "Runner differs from pre-run version")
    require(frozen["protocol_sha256"] == before["proof"]["sha256"],
            "Proof freeze differs from pre-run version")
    require(frozen["original_engine_sha256"] == before["original_engine"]["sha256"],
            "Original engine freeze differs from pre-run version")
    require(frozen["benchmarks_executed_at_freeze"] is False,
            "Proof receipt does not declare premeasurement freeze")
    require((extension / "PROTOKOL_I_DOWOD.md").stat().st_size == frozen["protocol_bytes"],
            "Proof length differs from freeze")
    require(sha256(extension / "pre_run_receipt.json") == after["pre_run_receipt_sha256"],
            "Execution receipt refers to different pre-run version")
    times = [datetime.fromisoformat(x) for x in
             (frozen["recorded_at_utc"], before["recorded_at_utc"], after["completed_at_utc"])]
    require(times[0] <= times[1] < times[2], "Recorded receipt times are out of order")
    require(after["returncode"] == 0 and after["timeout"] is False,
            "Execution did not complete successfully")
    require(before["network"] is False and before["adaptive_input_selection"] is False,
            "Unexpected benchmark scope")
    expected_bounds = {"bytes_per_trace": 100000, "records_per_trace": 12500,
                       "datasets": 9, "profiles": 3, "methods": 4,
                       "warmups": 3, "measured": 17}
    require(before["bounds"] == expected_bounds, "Benchmark protocol bounds differ")
    require(frozen["input_bytes_per_trace"] == 100000 and frozen["records_per_trace"] == 12500,
            "Frozen input budget differs")
    source = (root / "poc" / "results").resolve()
    require(len(before["source_files"]) == 18, "Expected eighteen original input files")
    for name, entry in before["source_files"].items():
        path = (source / name).resolve()
        require(path.is_relative_to(source), "Input receipt escapes source results")
        require(path.stat().st_size == entry["bytes"] and sha256(path) == entry["sha256"],
                f"Pre-run input differs: {name}")
        checked += 1
    return {"status": "PASS", "pre_run_files_checked": checked + 1,
            "input_budget_bytes": 100000,
            "receipt_order": "proof <= pre-run < completion",
            "timestamp_limit": "Recorded local timestamps, not an external timestamp authority."}


def run_command(argv, out, stem):
    with (out / f"{stem}.log").open("w", encoding="utf-8") as log:
        result = subprocess.run(argv, stdout=log, stderr=subprocess.STDOUT,
                                check=False, timeout=180)
    require(result.returncode == 0, f"{stem} failed; inspect {stem}.log")
    return {"status": "PASS", "returncode": result.returncode}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True,
                        help="new directory, outside the publication")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    out = args.out.resolve()
    require(not out.is_relative_to(root), "Output must be outside the publication")
    out.mkdir(parents=True, exist_ok=False)
    report = {"schema": "publication-verification-v2", "status": "RUNNING",
              "started_at_utc": datetime.now(timezone.utc).isoformat(),
              "python_version": sys.version, "checks": {},
              "limitations": ["Revalidates existing data; does not repeat timed C++ trials.",
                              "Does not establish availability loss, DoS or DDoS."]}
    try:
        report["checks"]["source_integrity"] = verify_original(root)
        report["checks"]["local_links"] = verify_links(root)
        print("PASS: original source hashes and publication links", flush=True)

        run_command([sys.executable, str(root / "poc" / "validate.py"),
                     "--output", str(root / "poc" / "results"),
                     "--report", str(out / "replay_validation.json")], out, "replay")
        actual = read_json(out / "replay_validation.json")
        published = read_json(root / "poc" / "validation_main.json")
        require(actual["status"] == "PASS", "Replay did not return PASS")
        compared = ("schema", "status", "mode", "N", "protocol_dataset_count",
                    "protocol_event_state_count", "validator_sha256", "datasets",
                    "files_sha256", "totals", "selected_dataset_ids")
        for key in compared:
            require(actual[key] == published[key], f"Replay differs: {key}")
        report["checks"]["independent_replay"] = {
            "status": "PASS", "compared_fields": list(compared),
            "totals": actual["totals"]}
        print("PASS: independent replay matches original evidence", flush=True)

        run_command([sys.executable, str(root / "dowody" / "analyze_stale.py"),
                     "--results", str(root / "poc" / "results"),
                     "--out", str(out / "stale")], out, "stale")
        actual = read_json(out / "stale" / "stale_analysis.json")
        published = read_json(root / "dowody" / "stale_analysis.json")
        # Execution timestamps differ. Every semantic field and every input
        # hash must still match; no counts or cases are normalized away.
        actual.pop("generated_at_utc", None)
        published.pop("generated_at_utc", None)
        require(actual == published, "Counterfactual report differs from publication")
        require((out / "stale" / "stale_summary.csv").read_bytes() ==
                (root / "dowody" / "stale_summary.csv").read_bytes(),
                "Counterfactual CSV differs from publication")
        report["checks"]["counterfactual_witness"] = {
            "status": "PASS", "totals": actual["totals"]}
        print("PASS: counterfactual witness and all real methods reproduced", flush=True)

        report["checks"]["equal_byte_provenance"] = verify_equal_byte_chain(root)
        run_command([sys.executable, str(root / "optymalizacja" / "validate_bytes.py"),
                     "--source", str(root / "poc" / "results"),
                     "--results", str(root / "optymalizacja" / "results"),
                     "--report", str(out / "equal_byte_validation.json")], out, "equal_byte_replay")
        actual = read_json(out / "equal_byte_validation.json")
        published = read_json(root / "optymalizacja" / "independent_validation.json")
        require(actual["status"] == "PASS", "Equal-byte replay did not return PASS")
        for value in (actual, published):
            value.pop("generated_at_utc", None)
            value.pop("python_version", None)
        require(actual == published, "Equal-byte replay differs from publication")
        report["checks"]["equal_byte_replay"] = {"status": "PASS", "totals": actual["totals"]}
        print("PASS: equal-byte proof versions, inputs, answers and counters", flush=True)

        run_command([sys.executable, str(root / "optymalizacja" / "analyze_bytes.py"),
                     "--results", str(root / "optymalizacja" / "results"),
                     "--out", str(out / "equal_byte_analysis"), "--no-figures"],
                    out, "equal_byte_analysis")
        actual = read_json(out / "equal_byte_analysis" / "summary.json")
        published = read_json(root / "optymalizacja" / "analiza" / "summary.json")
        published.pop("rendering", None)
        require(actual == published, "Equal-byte timing aggregates differ from publication")
        require((out / "equal_byte_analysis" / "horizon_summary.csv").read_bytes() ==
                (root / "optymalizacja" / "analiza" / "horizon_summary.csv").read_bytes(),
                "Equal-byte timing CSV differs from publication")
        report["checks"]["equal_byte_aggregates"] = {
            "status": "PASS", "timing_groups": len(actual["horizon"]),
            "figure_rendering": "not repeated; exact underlying observations verified"}
        print("PASS: equal-byte aggregates and preparation cost accounting", flush=True)
        report["status"] = "PASS"
    except Exception as error:
        report["status"] = "FAIL"
        report["error"] = f"{type(error).__name__}: {error}"
    report["finished_at_utc"] = datetime.now(timezone.utc).isoformat()
    (out / "verification.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": report["status"], "report": str(out / "verification.json"),
                      "error": report.get("error")}, ensure_ascii=False))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
