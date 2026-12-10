#!/usr/bin/env python3
"""Summarize the fixed 100 kB local experiment without rerunning it.

Analysis uses only Python's standard library. Matplotlib is required to render
the optional publication figures. Source CSV files are never modified.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import statistics
from pathlib import Path


KS = (64, 1024, 16384)
SEEDS = (1729, 2718, 31415)
PROFILES = ("READ", "CHANGE", "REPEAT_REVOKE")
METHODS = ("EAGER_INDEXED", "DIRECT_FACTORED", "VERSION_LAZY", "BITSET_EAGER")
LABELS = {"EAGER_INDEXED": "Indeks / EAGER", "DIRECT_FACTORED": "Fakty / DIRECT",
          "VERSION_LAZY": "Wersje / LAZY", "BITSET_EAGER": "Bitmapa / BITSET"}
COLORS = {"EAGER_INDEXED": "#b92b59", "DIRECT_FACTORED": "#1865ac",
          "VERSION_LAZY": "#ad6a00", "BITSET_EAGER": "#00877c"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def quantile(values, q):
    ordered = sorted(values)
    place = (len(ordered) - 1) * q
    lo, hi = math.floor(place), math.ceil(place)
    return ordered[lo] + (ordered[hi] - ordered[lo]) * (place - lo)


def summary(values):
    require(bool(values), "empty summary")
    return {"n": len(values), "median": statistics.median(values),
            "q25": quantile(values, 0.25), "q75": quantile(values, 0.75),
            "iqr": quantile(values, 0.75) - quantile(values, 0.25),
            "min": min(values), "max": max(values)}


def analyze(results):
    hashes = {}

    def read_csv(name):
        path = results / name
        raw = path.read_bytes()
        hashes[name] = hashlib.sha256(raw).hexdigest()
        with path.open(newline="", encoding="utf-8") as source:
            return list(csv.DictReader(source))

    all_measurements = read_csv("measurements.csv")
    all_counters = read_csv("counters.csv")
    construction = read_csv("construction.csv")
    preparation = read_csv("data_preparation.csv")
    calibration = read_csv("clock_calibration.csv")
    require(len(all_measurements) == 2160, "expected 2160 measurement rows")
    measurements = [r for r in all_measurements if r["phase"] == "measured"]
    counters = [r for r in all_counters if r["phase"] == "measured"]
    require(len(measurements) == len(counters) == 1836, "incomplete measured grid")
    require(all(int(r["input_bytes"]) == 100000 and int(r["records"]) == 12500
                for r in measurements), "unequal or incorrect input budget")
    counter_columns = list(all_counters[0])[8:]
    horizon = []
    lookup = {}
    for k in KS:
        for profile in PROFILES:
            for method in METHODS:
                selected = [r for r in measurements if int(r["K"]) == k and
                            r["profile"] == profile and r["method"] == method]
                require(len(selected) == 51, f"expected 51 observations: {k}/{profile}/{method}")
                require({(int(r["seed"]), int(r["trial"])) for r in selected} ==
                        {(s, t) for s in SEEDS for t in range(17)}, "unexpected seed/trial grid")
                observed = [{"seed": int(r["seed"]), "trial": int(r["trial"]),
                             "method_position": int(r["method_position"]),
                             "cpu_ns": int(r["horizon_cpu_ns"]),
                             "wall_ns": int(r["horizon_wall_ns"]),
                             "reset_cpu_ns": int(r["reset_cpu_ns"]),
                             "reset_wall_ns": int(r["reset_wall_ns"])}
                            for r in sorted(selected, key=lambda x: (int(x["seed"]), int(x["trial"])))]
                seed_stats = []
                exact_counters = []
                for seed in SEEDS:
                    seed_rows = [r for r in observed if r["seed"] == seed]
                    crows = [r for r in counters if int(r["K"]) == k and int(r["seed"]) == seed
                             and r["profile"] == profile and r["method"] == method]
                    require(len(crows) == 17, "expected 17 counters per seed")
                    values = {}
                    for column in counter_columns:
                        unique = {int(r[column]) for r in crows}
                        require(len(unique) == 1, f"counter differs between repeats: {column}")
                        values[column] = unique.pop()
                    exact_counters.append({"seed": seed, **values})
                    seed_stats.append({"seed": seed,
                                       "cpu_ns": summary([r["cpu_ns"] for r in seed_rows]),
                                       "wall_ns": summary([r["wall_ns"] for r in seed_rows])})
                entry = {"K": k, "profile": profile, "method": method,
                         "input_bytes": 100000, "records": 12500,
                         "cpu_ns": summary([r["cpu_ns"] for r in observed]),
                         "wall_ns": summary([r["wall_ns"] for r in observed]),
                         "reset_cpu_ns": summary([r["reset_cpu_ns"] for r in observed]),
                         "reset_wall_ns": summary([r["reset_wall_ns"] for r in observed]),
                         "by_seed": seed_stats, "counters_by_seed": exact_counters,
                         "observations": observed}
                horizon.append(entry)
                lookup[(k, profile, method)] = entry

    constructions = []
    c_lookup = {}
    require(len(construction) == 36 and len(preparation) == 9, "incomplete setup records")
    for k in KS:
        for method in METHODS:
            rows = [r for r in construction if int(r["K"]) == k and r["method"] == method]
            require(len(rows) == 3 and {int(r["seed"]) for r in rows} == set(SEEDS),
                    "expected one construction observation per seed")
            observations = [{"seed": int(r["seed"]), "cpu_ns": int(r["construction_cpu_ns"]),
                             "wall_ns": int(r["construction_wall_ns"]),
                             "estimated_owned_capacity_bytes": int(r["estimated_owned_capacity_bytes"])}
                            for r in rows]
            constructions.append({"K": k, "method": method,
                                  "cpu_ns": summary([r["cpu_ns"] for r in observations]),
                                  "wall_ns": summary([r["wall_ns"] for r in observations]),
                                  "estimated_owned_capacity_bytes":
                                  summary([r["estimated_owned_capacity_bytes"] for r in observations]),
                                  "observations": observations})
            for row in observations:
                c_lookup[(k, row["seed"], method)] = row
    prep_lookup = {(int(r["K"]), int(r["seed"])): r for r in preparation}
    setup_ledgers = []
    for k in KS:
        for profile in PROFILES:
            for method in METHODS:
                seed_ledgers = []
                for per_seed in lookup[(k, profile, method)]["by_seed"]:
                    seed = per_seed["seed"]
                    c = c_lookup[(k, seed, method)]
                    p = prep_lookup[(k, seed)]
                    entry = {"seed": seed}
                    for clock in ("cpu", "wall"):
                        construction_ns = c[f"{clock}_ns"]
                        horizon_median_ns = per_seed[f"{clock}_ns"]["median"]
                        preparation_ns = int(p[f"reconstruction_and_source_verification_{clock}_ns"])
                        entry[clock] = {"construction_ns": construction_ns,
                                        "horizon_median_ns": horizon_median_ns,
                                        "preparation_ns": preparation_ns,
                                        "construction_plus_horizon_ns": construction_ns + horizon_median_ns,
                                        "preparation_plus_construction_plus_horizon_ns":
                                        preparation_ns + construction_ns + horizon_median_ns}
                    seed_ledgers.append(entry)
                setup_ledgers.append({"K": k, "profile": profile, "method": method,
                                      "by_seed": seed_ledgers,
                                      "cpu_construction_plus_horizon_ns": summary(
                                          [r["cpu"]["construction_plus_horizon_ns"] for r in seed_ledgers]),
                                      "wall_construction_plus_horizon_ns": summary(
                                          [r["wall"]["construction_plus_horizon_ns"] for r in seed_ledgers]),
                                      "cpu_preparation_plus_construction_plus_horizon_ns": summary(
                                          [r["cpu"]["preparation_plus_construction_plus_horizon_ns"] for r in seed_ledgers]),
                                      "wall_preparation_plus_construction_plus_horizon_ns": summary(
                                          [r["wall"]["preparation_plus_construction_plus_horizon_ns"] for r in seed_ledgers])})

    profile_ratios, method_ratios = [], []
    for k in KS:
        for method in METHODS:
            profile_ratios.append({"K": k, "method": method, **{
                f"change_over_read_{clock}_ratio_of_pooled_medians":
                lookup[(k, "CHANGE", method)][f"{clock}_ns"]["median"] /
                lookup[(k, "READ", method)][f"{clock}_ns"]["median"]
                for clock in ("cpu", "wall")}})
        for profile in PROFILES:
            entry = {"K": k, "profile": profile}
            for clock in ("cpu", "wall"):
                eager = lookup[(k, profile, "EAGER_INDEXED")][f"{clock}_ns"]["median"]
                bitset = lookup[(k, profile, "BITSET_EAGER")][f"{clock}_ns"]["median"]
                entry[f"eager_over_bitset_{clock}_ratio_of_pooled_medians"] = eager / bitset
                entry[f"bitset_{clock}_reduction_percent_vs_eager"] = 100 * (1 - bitset / eager)
            method_ratios.append(entry)

    return {"schema": "equal-byte-analysis-v1", "status": "COMPLETE",
            "input_budget_bytes": 100000, "unit": "decimal kB", "records_per_input": 12500,
            "source_sha256": hashes,
            "filters": {"horizon": {"phase": "measured", "K": list(KS),
                                    "profiles": list(PROFILES), "methods": list(METHODS)},
                        "construction": "one separate observation for every dataset and method"},
            "aggregation": {"time_unit": "ns", "pooled_n": 51, "per_seed_n": 17,
                            "seed_count": 3, "environment_count": 1,
                            "median": "statistics.median",
                            "quartiles": "linear interpolation at q*(n-1)",
                            "outlier_removal": False,
                            "setup_ledger": "For each seed: its observed construction + median of its 17 horizon times; then summarize three seed ledgers. Preparation is optionally added separately."},
            "limitations": ["Local memory-buffer processing, not HTTP, a service or an availability measurement.",
                            "Equal bytes and record counts do not imply equal operations or payload reads.",
                            "CHANGE/READ combines an update with changed subsequent authorization outcomes.",
                            "Repeated revocations are idempotent and do not repeat dependency revalidation.",
                            "Bitmap word work and changed bits differ from scalar evaluations and CPU instructions.",
                            "IQR is descriptive, not a confidence interval. Repeats share three datasets and one machine environment.",
                            "Setup ledgers add separately observed quantities; they are not continuous cold-start timings.",
                            "No batch-count break-even or service throughput is extrapolated from reset-based trials."],
            "horizon": horizon, "construction": constructions,
            "data_preparation": [{k: int(v) if k != "dataset_id" else v for k, v in r.items()}
                                 for r in preparation],
            "single_input_setup_ledgers": setup_ledgers,
            "profile_ratios": profile_ratios, "method_ratios": method_ratios,
            "clock_calibration": {"cpu_ns": summary([int(r["cpu_ns"]) for r in calibration]),
                                  "wall_ns": summary([int(r["wall_ns"]) for r in calibration])}}


def draw_figures(data, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    from matplotlib.ticker import ScalarFormatter

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "axes.spines.top": False, "axes.spines.right": False,
                         "axes.labelcolor": "#243b4d", "text.color": "#243b4d",
                         "axes.edgecolor": "#bcc8cf", "savefig.facecolor": "white",
                         "svg.hashsalt": "equal-bytes-fixed-v1"})
    lookup = {(r["K"], r["profile"], r["method"]): r for r in data["horizon"]}
    titles = {"READ": "READ\n12 500 odczytów",
              "CHANGE": "CHANGE\n1 cofnięcie + 12 499 odczytów",
              "REPEAT_REVOKE": "REPEAT_REVOKE\n12 500 identycznych cofnięć"}
    for clock, filename in (("cpu", "01_cpu_100kb"), ("wall", "02_wall_100kb")):
        fig, axes = plt.subplots(1, 3, figsize=(17.5, 6.7))
        for ax, profile in zip(axes, PROFILES):
            for mi, method in enumerate(METHODS):
                offset = (mi - 1.5) * 0.17
                color = COLORS[method]
                for xi, k in enumerate(KS):
                    entry = lookup[(k, profile, method)]
                    center = xi + offset
                    observations = entry["observations"]
                    # Deterministic horizontal jitter only; measured y-values unchanged.
                    jitter = [(((i * 19) % 51) / 50 - 0.5) * 0.085 for i in range(len(observations))]
                    values = [r[f"{clock}_ns"] / 1000 for r in observations]
                    ax.scatter([center + j for j in jitter], values, s=12,
                               color=color, alpha=0.25, edgecolors="none", zorder=2)
                    stats = entry[f"{clock}_ns"]
                    median = stats["median"] / 1000
                    ax.errorbar(center, median,
                                yerr=[[(stats["median"] - stats["q25"]) / 1000],
                                      [(stats["q75"] - stats["median"]) / 1000]],
                                fmt="D", markersize=5, linewidth=1.6, capsize=3,
                                color=color, markeredgecolor="white", zorder=4)
            ax.set_title(titles[profile], fontsize=13, fontweight="bold", pad=15)
            ax.set_xticks(range(len(KS)), ["64", "1024", "16 384"])
            ax.set_xlim(-0.55, 2.55)
            ax.set_xlabel("K — dokumenty zależne od grupy 0", labelpad=10)
            ax.set_yscale("log")
            all_values = [o[f"{clock}_ns"] / 1000 for k in KS for m in METHODS
                          for o in lookup[(k, profile, m)]["observations"]]
            ax.set_ylim(min(all_values) / 1.3, max(all_values) * 1.4)
            ax.yaxis.set_major_formatter(ScalarFormatter())
            ax.grid(axis="y", which="both", color="#e4e9ec", linewidth=0.7)
            ax.set_axisbelow(True)
            ax.set_ylabel(("CPU" if clock == "cpu" else "Czas ścienny") + " całego wejścia [µs; skala log]")
        fig.suptitle("Ten sam budżet: 100 000 bajtów, 12 500 rekordów",
                     fontsize=19, fontweight="bold", x=0.06, ha="left", y=0.99)
        fig.text(0.06, 0.925, "Dekodowanie i obsługa lokalnego bufora • N = 65 536 • różne operacje i wyniki autoryzacji",
                 fontsize=11, color="#526a7c")
        handles = [Line2D([0], [0], color=COLORS[m], marker="D", linewidth=0,
                          markersize=7, label=LABELS[m]) for m in METHODS]
        fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 0.085),
                   ncol=4, frameon=False, fontsize=11)
        fig.text(0.06, 0.045,
                 "Punkty: wszystkie 51 obserwacji (17 × 3 ziarna). Romby: mediana. Belki: IQR opisowy, bez usuwania obserwacji.",
                 fontsize=10, color="#526a7c")
        fig.text(0.06, 0.012,
                 "Osie Y mają własne zakresy. Konstrukcja, reset, eksport i weryfikacja poza timerem. Nie mierzono HTTP ani dostępności usługi.",
                 fontsize=10, color="#526a7c")
        fig.subplots_adjust(left=0.065, right=0.985, top=0.78, bottom=0.25, wspace=0.33)
        for suffix in ("png", "svg"):
            fig.savefig(out / f"{filename}.{suffix}", dpi=170,
                        metadata={"Creator": "analyze_bytes.py"} if suffix == "svg" else None)
        plt.close(fig)
    return {"matplotlib_version": matplotlib.__version__, "figures": ["01_cpu_100kb", "02_wall_100kb"]}


def main():
    root = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, default=root / "results")
    parser.add_argument("--out", type=Path, default=root / "analiza")
    parser.add_argument("--no-figures", action="store_true", help="standard-library summary only")
    args = parser.parse_args()
    source, out = args.results.resolve(), args.out.resolve()
    require(not out.is_relative_to(source), "output must be outside raw results")
    out.mkdir(parents=True, exist_ok=True)
    data = analyze(source)
    if not args.no_figures:
        data["rendering"] = draw_figures(data, out)
    (out / "summary.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with (out / "horizon_summary.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["K", "profile", "method", "n", "cpu_median_ns", "cpu_q25_ns", "cpu_q75_ns",
                         "wall_median_ns", "wall_q25_ns", "wall_q75_ns"])
        for row in data["horizon"]:
            writer.writerow([row["K"], row["profile"], row["method"], row["cpu_ns"]["n"],
                             row["cpu_ns"]["median"], row["cpu_ns"]["q25"], row["cpu_ns"]["q75"],
                             row["wall_ns"]["median"], row["wall_ns"]["q25"], row["wall_ns"]["q75"]])
    print(json.dumps({"status": data["status"], "groups": len(data["horizon"]),
                      "observations": sum(r["cpu_ns"]["n"] for r in data["horizon"]),
                      "output": str(out)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
