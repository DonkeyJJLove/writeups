#!/usr/bin/env python3
"""Verify the complete published evidence chain without changing source data.

This verifies existing exports; it does not rerun timed C++ trials or exercise
any service. Use poc/run_poc.py separately for a new fixed benchmark run.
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
    for path in (root / "README.md", root / "dowody" / "dowod_stale.md"):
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
    report = {"schema": "publication-verification-v1", "status": "RUNNING",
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
