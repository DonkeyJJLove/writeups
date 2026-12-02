#!/usr/bin/env python3
"""Synthetic complexity debt model, no network/AI; all counts exact."""
from itertools import product
from fractions import Fraction
from decimal import Decimal
import csv
import sys

BUDGET_PLN = 1_000_000
COST_GROSZ = 1
MAX_TESTS = BUDGET_PLN * 100 // COST_GROSZ

def scenarios(d, h):
    return (2 ** h) * (12 ** d)

def enumerate_toy():
    omega = set(product(range(16), product("ABCD", repeat=4)))
    r0 = {t for t in omega if not (t[0] & 1)}
    r_ai = omega
    verified = r0
    faults = {t for t in omega if (t[0] & 1) and t[1][-2:] == ("A", "B")}
    debt = (r_ai - r0) - verified
    latent = debt & faults
    assert (len(omega), len(r0), len(debt), len(latent), len(debt-faults)) == (4096, 2048, 2048, 128, 1920)
    controls = {
        "local": lambda t: True,
        "conservative": lambda t: t[1][-2:] != ("A", "B"),
        "full_state": lambda t: not ((t[0] & 1) and t[1][-2:] == ("A", "B")),
    }
    results = {}
    for name, allows in controls.items():
        false_accept = sum(allows(t) and t in faults for t in omega)
        false_reject = sum(not allows(t) and t not in faults for t in omega)
        results[name] = (false_accept, false_reject, len(omega) - false_accept - false_reject)
    assert results == {"local": (128, 0, 3968), "conservative": (0, 128, 3968), "full_state": (0, 0, 4096)}
    return results

def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["depth", "hidden_bits", "scenarios", "cost_grosz", "cost_pln", "budget_tests", "uncovered_min", "max_coverage_fraction", "gap_factor"])
    for h in range(0, 17, 2):
        for d in range(1, 13):
            n = scenarios(d, h)
            cost_grosz = n * COST_GROSZ
            writer.writerow([d, h, n, cost_grosz, str(Decimal(cost_grosz)/100), MAX_TESTS, max(0,n-MAX_TESTS), str(Fraction(min(n,MAX_TESTS),n)), str(Fraction(n,MAX_TESTS))])
    assert scenarios(4,8) == 5_308_416
    assert scenarios(8,8) == 110_075_314_176
    assert scenarios(12,8) == 2_282_521_714_753_536
    assert 12**8 == 429_981_696
    for name, row in enumerate_toy().items():
        print(f"{name}: false_accept={row[0]}, false_reject={row[1]}, correct={row[2]}", file=sys.stderr)
    print("Assertions passed; synthetic model only.", file=sys.stderr)

if __name__ == "__main__":
    main()
