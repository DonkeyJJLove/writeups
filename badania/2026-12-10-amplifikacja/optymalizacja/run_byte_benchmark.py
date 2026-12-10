#!/usr/bin/env python3
"""Compile and execute the fixed local 100 kB experiment in a new directory.

No workload bounds are configurable. This is not a network client. Compilation,
source preparation, clocks and the existing shared state are separately recorded.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import resource
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

KS = (64, 1024, 16384)
SEEDS = (1729, 2718, 31415)
FLAGS = ("-std=c++20", "-O3", "-Wall", "-Wextra", "-pedantic")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=here.parent / "poc" / "results")
    parser.add_argument("--out", type=Path, required=True, help="new output directory")
    args = parser.parse_args()
    source = args.source.resolve()
    out = args.out.resolve()
    if out.is_relative_to(source):
        raise SystemExit("Output must be outside the frozen source results tree")
    out.mkdir(parents=True, exist_ok=False)
    proof = here / "PROTOKOL_I_DOWOD.md"
    code = here / "byte_benchmark.cpp"
    original = here.parent / "poc" / "poc.cpp"
    binary = out / "byte_benchmark"
    compiler = subprocess.run(["g++", "--version"], capture_output=True, text=True, check=True).stdout.splitlines()[0]
    cpu_models = sorted({line.split(":", 1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                         if line.startswith("model name")})
    environment = {"platform": platform.platform(), "python": platform.python_version(),
                   "compiler": compiler, "cpu_models": cpu_models,
                   "cpu_count": os.cpu_count(), "affinity_count": len(os.sched_getaffinity(0)),
                   "compiler_flags": list(FLAGS)}
    write(out / "environment.json", environment)
    command = ["g++", *FLAGS, str(code), "-o", str(binary)]
    with (out / "build.log").open("w", encoding="utf-8") as log:
        result = subprocess.run(command, stdout=log, stderr=subprocess.STDOUT, timeout=120, check=False)
    if result.returncode:
        raise SystemExit(f"Compilation failed: {out / 'build.log'}")
    source_hashes = {}
    for k in KS:
        for seed in SEEDS:
            for name in ("docs.bin", "queries_qN.u32le"):
                path = Path("datasets") / f"k{k}_s{seed}" / name
                source_hashes[path.as_posix()] = {"bytes": (source / path).stat().st_size,
                                                "sha256": sha(source / path)}
    before = {"schema": "byte-budget-pre-run-v1", "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
              "proof": {"file": proof.name, "sha256": sha(proof)},
              "benchmark": {"file": code.name, "sha256": sha(code)},
              "original_engine": {"file": "../poc/poc.cpp", "sha256": sha(original)},
              "runner_sha256": sha(Path(__file__)), "binary_sha256": sha(binary),
              "compiler_flags": list(FLAGS), "source_files": source_hashes,
              "bounds": {"bytes_per_trace": 100000, "records_per_trace": 12500,
                         "datasets": 9, "profiles": 3, "methods": 4, "warmups": 3, "measured": 17},
              "network": False, "adaptive_input_selection": False}
    write(out / "pre_run_receipt.json", before)
    command = [str(binary), "--source", str(source), "--out", str(out / "results")]
    usage0 = resource.getrusage(resource.RUSAGE_CHILDREN)
    started = time.perf_counter_ns()
    timeout = False
    with (out / "execution.log").open("w", encoding="utf-8") as log:
        try:
            result = subprocess.run(command, stdout=log, stderr=subprocess.STDOUT, timeout=210, check=False)
            returncode = result.returncode
        except subprocess.TimeoutExpired:
            timeout = True
            returncode = None
    wall = (time.perf_counter_ns() - started) / 1e9
    usage1 = resource.getrusage(resource.RUSAGE_CHILDREN)
    receipt = {"schema": "byte-budget-execution-v1", "completed_at_utc": datetime.now(timezone.utc).isoformat(),
               "returncode": returncode, "timeout": timeout, "elapsed_wall_seconds": wall,
               "child_user_cpu_seconds": usage1.ru_utime - usage0.ru_utime,
               "child_system_cpu_seconds": usage1.ru_stime - usage0.ru_stime,
               "pre_run_receipt_sha256": sha(out / "pre_run_receipt.json"),
               "status_file": "results/status.json"}
    write(out / "execution_receipt.json", receipt)
    if returncode != 0:
        raise SystemExit(f"Fixed benchmark failed; output retained in {out}")
    status = json.loads((out / "results" / "status.json").read_text())
    if not status.get("complete") or status.get("rows") != 2160 or status.get("measured_rows") != 1836:
        raise SystemExit("Fixed experiment did not complete its declared grid")
    traces = []
    for path in sorted((out / "results" / "traces").rglob("*.bin")):
        if path.stat().st_size != 100000:
            raise SystemExit(f"Wrong trace size: {path}")
        traces.append({"path": path.relative_to(out / "results").as_posix(),
                       "bytes": path.stat().st_size, "sha256": sha(path)})
    if len(traces) != 27:
        raise SystemExit("Expected 27 complete fixed traces")
    write(out / "trace_manifest.json", {"schema": "fixed-byte-traces-v1", "count": len(traces),
                                       "bytes_each": 100000, "traces": traces})
    print(json.dumps({"status": "PASS", "output": str(out), "rows": status["rows"],
                      "measured_rows": status["measured_rows"], "trace_count": len(traces)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
