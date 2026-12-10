#!/usr/bin/env python3
"""Rebuild publication figures from the frozen original CSV observations.

Default input: ../poc/results, relative to this script. No network access,
benchmark execution, omitted outliers, fitted capacity, or simulated failures.
Only matplotlib is required beyond the Python standard library.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import statistics

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from matplotlib.ticker import FixedLocator, FuncFormatter


KS = (64, 1024, 16384)
METHODS = ("EAGER_INDEXED", "DIRECT_FACTORED", "VERSION_LAZY")
COLORS = {"EAGER_INDEXED": "#ad3153", "DIRECT_FACTORED": "#1764a6", "VERSION_LAZY": "#087f72"}
BG = "#ffffff"
INK = "#182f43"
MUTED = "#526779"


def number(value: float, digits: int = 0) -> str:
    text = f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")
    return text


def percentile(values, p):
    """Linear interpolation at (n-1)*p; descriptive, not a confidence interval."""
    values = sorted(values)
    index = (len(values) - 1) * p
    lo, hi = math.floor(index), math.ceil(index)
    return values[lo] + (values[hi] - values[lo]) * (index - lo)


def stats(rows, field):
    values = [int(row[field]) for row in rows]
    return {
        "n": len(values), "field": field, "unit": "ns",
        "median": statistics.median(values),
        "p25_linear": percentile(values, .25), "p75_linear": percentile(values, .75),
        "minimum": min(values), "maximum": max(values),
        "observations": [{"dataset_id": row["dataset_id"], "trial": int(row["trial"]),
                          "value_ns": int(row[field])} for row in rows],
    }


def select(rows, **filters):
    return [row for row in rows if all(str(row[key]) == str(value) for key, value in filters.items())]


def save(fig, out, stem):
    fig.savefig(out / f"{stem}.svg", facecolor=BG, bbox_inches="tight", metadata={"Date": None})
    fig.savefig(out / f"{stem}.png", dpi=180, facecolor=BG, bbox_inches="tight")
    plt.close(fig)


def caption(fig, text, y=.025):
    fig.text(.055, y, text, fontsize=9.4, color=MUTED, va="bottom", linespacing=1.5)


def mechanism(out):
    fig, ax = plt.subplots(figsize=(13, 8.5))
    fig.subplots_adjust(left=.025, right=.985, bottom=.13, top=.86)
    ax.set(xlim=(0, 1), ylim=(0, 1))
    ax.axis("off")
    fig.suptitle("Jedno cofnięcie uprawnienia: zależność → praca → skutek", x=.055, y=.98,
                 ha="left", color=INK, fontsize=20, fontweight="bold")
    fig.text(.055, .925, "Konstrukcja modelu; liczby dla K = 16 384 spośród N = 65 536 dokumentów",
             fontsize=12, color=MUTED)

    def box(x, y, w, h, text, fill, edge, fontsize=11.2, bold=False):
        patch = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.009,rounding_size=0.014",
                              linewidth=1.3, edgecolor=edge, facecolor=fill)
        ax.add_patch(patch)
        ax.text(x+w/2, y+h/2, text, ha="center", va="center", fontsize=fontsize,
                color=INK, linespacing=1.45, fontweight="bold" if bold else "normal")

    def arrow(a, b, color=MUTED):
        ax.annotate("", xy=b, xytext=a,
                    arrowprops={"arrowstyle": "-|>", "color": color, "lw": 1.4,
                                "shrinkA": 1, "shrinkB": 1})

    box(.08, .875, .88, .10, "Cofnięcie członkostwa w grupie g₀: jeden zmieniony fakt, U = 1",
        "#eaf1f8", "#437ba1", 12.5, True)
    ax.plot([.045, .045], [.925, .105], color=MUTED, lw=1.2)
    ax.plot([.045, .071], [.925, .925], color=MUTED, lw=1.2)
    for x, label in ((.225, "Klasa dokumentów"), (.545, "EAGER_INDEXED"), (.845, "Wynik decyzji")):
        ax.text(x, .808, label, ha="center", va="center", color=MUTED, fontsize=11, fontweight="bold")
    rows = [
        (.64, "Tylko grupa g₀\nK/2 = 8 192", "Ponowna ocena\n8 192 kontroli", "ZGODA → ODMOWA\n8 192 zmian", "#fbeaf0", "#ad3153"),
        (.46, "Grupy g₀ i g₁\nK/4 = 4 096", "Ponowna ocena\n4 096 kontroli", "ZGODA → ZGODA\n0 zmian", "#eaf2fa", "#1764a6"),
        (.28, "Bezpośrednia zgoda\nK/8 = 2 048", "Pominięcie w indeksie\n0 kontroli", "ZGODA → ZGODA\n0 zmian", "#eef3f6", "#617786"),
        (.10, "Lokalny zakaz\nK/8 = 2 048", "Pominięcie w indeksie\n0 kontroli", "ODMOWA → ODMOWA\n0 zmian", "#eef3f6", "#617786"),
    ]
    for y, left, mid, right, fill, edge in rows:
        box(.08, y-.065, .29, .13, left, fill, edge)
        box(.43, y-.065, .23, .13, mid, fill, edge)
        box(.73, y-.065, .23, .13, right, fill, edge, 10.7)
        arrow((.045, y), (.071, y), edge)
        arrow((.379, y), (.421, y), edge)
        arrow((.669, y), (.721, y), edge)
    caption(fig, "R = 3K/4 = 12 288 ponownych ocen   •   L = K/2 = 8 192 zmienionych decyzji\n"
                 "R/U = 12 288 ocen na zmieniony fakt. Licznik pracy nie jest współczynnikiem kosztu CPU.", .025)
    save(fig, out, "01_mechanizm")


def counts_figure(data, out):
    fig, ax = plt.subplots(figsize=(11.5, 6.8))
    fig.subplots_adjust(left=.10, right=.95, top=.79, bottom=.22)
    fig.suptitle("Zależności określają liczbę kontroli i zmian decyzji", x=.055, y=.97,
                 ha="left", color=INK, fontsize=19, fontweight="bold")
    fig.text(.055, .885, "Stałe N = 65 536; SHARED_REVOKE; EAGER_INDEXED; Q = 0; U = 1",
             fontsize=11.5, color=MUTED)
    for field, label, color, marker in (("R", "R — wykonane ponowne oceny (3K/4)", "#ad3153", "o"),
                                       ("L", "L — zmienione decyzje (K/2)", "#1764a6", "s")):
        ys = [item[field] for item in data]
        ax.plot(KS, ys, linestyle="--", linewidth=1.4, marker=marker, markersize=8,
                color=color, label=label)
        for x, y in zip(KS, ys):
            ax.annotate(number(y), (x, y), xytext=(0, 12 if field == "R" else -21),
                        textcoords="offset points", ha="center", fontsize=11.5,
                        fontweight="bold", color=color)
    ax.set_xscale("log", base=2)
    ax.set_yscale("log", base=2)
    ax.set_xlim(40, 26000)
    ax.set_ylim(14, 23000)
    ax.xaxis.set_major_locator(FixedLocator(KS))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: number(x)))
    ax.yaxis.set_major_locator(FixedLocator([32, 128, 512, 2048, 8192]))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: number(x)))
    ax.set_xlabel("K — dokumenty odwołujące się do grupy g₀ (skala logarytmiczna)", labelpad=12)
    ax.set_ylabel("Liczba operacji / zmian (skala logarytmiczna)", labelpad=12)
    ax.grid(which="major", color="#dce4eb", linewidth=.8)
    ax.legend(loc="upper left", frameon=False, fontsize=10.4)
    caption(fig, "Każdy punkt: identyczny wynik w 51 próbach (3 ziarna × 17). Nie pominięto żadnej próby.\n"
                 "Linie łączą trzy badane K; nie oznaczają dodatkowych pomiarów. R/L = 1,5 dla tej reprezentacji.")
    save(fig, out, "02_liczniki")


def observations(ax, stat, x, color, unit_divisor, seed_jitter=0):
    values = [o["value_ns"] / unit_divisor for o in stat["observations"]]
    # Fixed jitter depends only on the observation order, never on its value.
    xs = [x + (((i * 19 + seed_jitter) % 53) / 52 - .5) * .32 for i in range(len(values))]
    ax.scatter(xs, values, s=14, alpha=.42, color=color, linewidths=0, zorder=2)
    q25, q75 = stat["p25_linear"] / unit_divisor, stat["p75_linear"] / unit_divisor
    med = stat["median"] / unit_divisor
    ax.add_patch(Rectangle((x-.19, q25), .38, q75-q25, facecolor=color,
                           edgecolor=color, alpha=.16, zorder=3))
    ax.hlines([q25, q75], x-.19, x+.19, color=color, linewidth=1.0, zorder=4)
    ax.hlines(med, x-.21, x+.21, color=INK, linewidth=2.3, zorder=5)
    return med


def update_figure(data, out):
    fig, axes = plt.subplots(1, 2, figsize=(13.1, 6.7), sharey=False)
    fig.subplots_adjust(left=.075, right=.975, top=.77, bottom=.23, wspace=.28)
    fig.suptitle("Czas jednej aktualizacji rośnie wraz z zależnym zbiorem", x=.055, y=.97,
                 ha="left", color=INK, fontsize=19, fontweight="bold")
    fig.text(.055, .885, "SHARED_REVOKE; EAGER_INDEXED; Q = 0; 51 prób na każde K i każdy zegar",
             fontsize=11.4, color=MUTED)
    for ax, field, title, color in zip(axes, ("cpu", "wall"), ("Czas CPU", "Czas ścienny"), ("#ad3153", "#1764a6")):
        for i, item in enumerate(data):
            st = item[field]
            med = observations(ax, st, i, color, 1000)
            ax.text(i, st["maximum"]/1000*1.16, number(med, 3), ha="center", va="bottom",
                    fontsize=11.5, color=INK, fontweight="bold")
        ax.set_yscale("log")
        lower = min(item[field]["minimum"] for item in data) / 1000 * .78
        upper = max(item[field]["maximum"] for item in data) / 1000 * 1.65
        ax.set_ylim(lower, upper)
        ax.yaxis.set_major_locator(FixedLocator([.1, .2, .5, 1, 5, 10, 50, 100]))
        ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: number(x, 1) if x < 1 else number(x)))
        ax.set_xticks(range(len(KS)), [number(k) for k in KS])
        ax.set_xlabel("K — zależne dokumenty", labelpad=11)
        ax.set_ylabel("Mikrosekundy (µs); skala logarytmiczna", labelpad=9)
        ax.set_title(title, fontsize=13.5, fontweight="bold", loc="left", pad=15)
        ax.grid(axis="y", which="major", color="#dce4eb", linewidth=.8)
    caption(fig, "Punkty: wszystkie obserwacje. Czarna kreska: mediana. Pas: zakres kwartylowy (P25–P75).\n"
                 "Liczby nad punktami: mediana w µs. Próby są powtórzeniami w obrębie 3 ziaren, nie 51 niezależnymi środowiskami.\n"
                 "Czas obejmuje narzut zegara; bez odejmowania kalibracji. To pomiar lokalnej operacji, nie opóźnienia usługi.")
    save(fig, out, "03_czas_aktualizacji")


def horizon_figure(data, out):
    fig, axes = plt.subplots(1, 2, figsize=(13.1, 6.9))
    fig.subplots_adjust(left=.075, right=.975, top=.77, bottom=.25, wspace=.28)
    fig.suptitle("Koszt aktualizacji trzeba rozliczyć razem z odczytami", x=.055, y=.97,
                 ha="left", color=INK, fontsize=19, fontweight="bold")
    fig.text(.055, .885, "SHARED_REVOKE; K = 16 384; N = 65 536; mediana 51 prób na metodę i profil",
             fontsize=11.4, color=MUTED)
    for ax, q, divisor, unit in zip(axes, (64, 65536), (1000, 1_000_000), ("µs", "ms")):
        group = data[str(q)]
        for i, method in enumerate(METHODS):
            st = group[method]
            med = observations(ax, st, i, COLORS[method], divisor)
            top = st["maximum"]/divisor
            offset = top * .15 if q == 64 else .045
            ax.text(i, top + offset, number(med, 3 if q == 64 else 6), ha="center",
                    va="bottom", color=INK, fontweight="bold", fontsize=11.4)
        ax.set_xticks(range(3), ["EAGER\nnatychmiastowo", "DIRECT\nbieżące fakty", "LAZY\nwersjonowanie"])
        ax.set_xlim(-.5, 2.5)
        ax.set_title("64 późniejsze odczyty" if q == 64 else "Odczyt wszystkich 65 536 dokumentów",
                     fontsize=13.2, fontweight="bold", loc="left", pad=15)
        if q == 64:
            ax.set_yscale("log")
            ax.set_ylim(.35, 100)
            ax.yaxis.set_major_locator(FixedLocator([.5, 1, 5, 10, 50, 100]))
            ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: number(x, 1) if x < 1 else number(x)))
        else:
            maxv=max(s["maximum"]/divisor for s in group.values())
            ax.set_ylim(0, maxv*1.13)
            ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: number(x, 1)))
        ax.set_ylabel(f"CPU aktualizacji + odczytów ({unit})" + ("; skala log." if q == 64 else ""), labelpad=9)
        ax.grid(axis="y", which="major", color="#dce4eb", linewidth=.8)
    caption(fig, "Punkty: wszystkie obserwacje. Czarna kreska: mediana. Pas: P25–P75. Liczby: mediany w jednostce panelu.\n"
                 "Horyzont = suma oddzielnych timerów aktualizacji i bloku Query; bez konstrukcji, resetu, eksportu i walidacji.\n"
                 "Panele mają różne jednostki i skale. Zmiana rankingu dotyczy tych dwóch ustalonych profili użycia.")
    save(fig, out, "04_horyzont")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, default=Path(__file__).resolve().parent.parent / "poc" / "results")
    parser.add_argument("--out", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    with (args.results / "measurements.csv").open(newline="") as handle:
        measurements = list(csv.DictReader(handle))
    with (args.results / "counters.csv").open(newline="") as handle:
        counters = list(csv.DictReader(handle))
    base = {"phase": "measured", "event": "SHARED_REVOKE"}
    update_filter = dict(base, Q=0, method="EAGER_INDEXED")
    counter_filter = dict(update_filter, scope="update")
    counts, update = [], []
    for k in KS:
        cs = select(counters, **counter_filter, K=k)
        ms = select(measurements, **update_filter, K=k)
        assert len(cs) == len(ms) == 51
        assert {int(r["authorization_evaluations"]) for r in cs} == {3*k//4}
        assert {int(r["decision_value_writes"]) for r in cs} == {k//2}
        assert {int(r["source_writes"]) for r in cs} == {1}
        assert {int(r["L"]) for r in ms} == {k//2}
        counts.append({"K": k, "n": len(cs), "U": 1, "R": 3*k//4, "L": k//2,
                       "R_over_U": 3*k//4, "R_over_L": 1.5})
        update.append({"K": k, "cpu": stats(ms, "update_cpu_ns"), "wall": stats(ms, "update_wall_ns")})
    horizon = {}
    for q in (64, 65536):
        horizon[str(q)] = {}
        for method in METHODS:
            rows = select(measurements, **base, K=16384, Q=q, method=method)
            assert len(rows) == 51
            assert all(int(r["horizon_cpu_ns"]) == int(r["update_cpu_ns"]) + int(r["query_cpu_ns"]) for r in rows)
            horizon[str(q)][method] = stats(rows, "horizon_cpu_ns")
    source_hashes = {name: hashlib.sha256((args.results/name).read_bytes()).hexdigest()
                     for name in ("measurements.csv", "counters.csv")}
    data = {"schema_version": 1, "source_files_relative_to_publication":
            {"poc/results/"+name: {"sha256": digest} for name, digest in source_hashes.items()},
            "filters": {"counts": counter_filter, "update_time": update_filter,
                        "horizon_time": dict(base, K=16384, Q=[64, 65536], method=list(METHODS))},
            "aggregation": {"n_per_group": 51, "seeds": [1729, 2718, 31415],
                            "measured_trials_per_seed": 17, "outlier_removal": False,
                            "quartiles": "linear interpolation at (n-1)*p; descriptive IQR, not confidence interval",
                            "timer_overhead_subtracted": False},
            "counts": counts, "update_time": update, "horizon_cpu_time": horizon,
            "interpretation_limits": ["No service availability, queue, attack traffic, DoS, or DDoS was measured.",
                                      "Repeated trials are nested in three seeds on one reported environment.",
                                      "R/U is an operation count ratio, not a CPU ratio."]}
    (args.out/"dane_wykresow.json").write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5,
                         "axes.spines.top": False, "axes.spines.right": False,
                         "axes.edgecolor": "#8a9ba8", "axes.labelcolor": INK,
                         "xtick.color": INK, "ytick.color": INK, "text.color": INK,
                         "svg.hashsalt": "amplifikacja-2026-12-10", "axes.titlepad": 12})
    mechanism(args.out)
    counts_figure(counts, args.out)
    update_figure(update, args.out)
    horizon_figure(horizon, args.out)
    print(json.dumps({"status": "PASS", "figures": 4, "formats": ["SVG", "PNG"],
                      "counts": counts,
                      "update_cpu_median_us": [x["cpu"]["median"]/1000 for x in update],
                      "update_wall_median_us": [x["wall"]["median"]/1000 for x in update],
                      "horizon_cpu_median_ns": {q: {m: v["median"] for m, v in rows.items()} for q, rows in horizon.items()}}, ensure_ascii=False))


if __name__ == "__main__":
    main()
