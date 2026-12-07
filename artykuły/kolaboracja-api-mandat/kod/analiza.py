"""Diagnostyka projekcji i zmiany rozkładu na zapisanych obserwacjach."""
import csv
import gzip
from collections import Counter, defaultdict
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "dowody"
with gzip.open(root / "proby.csv.gz", "rt") as f:
    rows = list(csv.DictReader(f))
with (root / "falsyfikacja.csv").open("w") as f:
    out = csv.writer(f)
    out.writerow(["test", "wariant", "licznik", "mianownik"])
    ref = [r for r in rows if r["phase"] == "finite" and r["policy"] == "full"]
    for omit in ["none", "generation", "object", "contract", "context"]:
        cells = defaultdict(Counter)
        for r in ref:
            if "1" in r["unavailable"]:
                continue
            mask = [i for i, k in enumerate(("generation","object","contract")) if k != omit]
            projection = (r["age"], tuple(r["pre_changes"][i] for i in mask), None if omit == "context" else r["context"])
            cells[projection][r["allowed"]] += 1
        lost = sum(c["0"] * c["1"] for c in cells.values())
        n0 = sum(c["0"] for c in cells.values())
        n1 = sum(c["1"] for c in cells.values())
        out.writerow(["lost_opposite_pairs",omit,lost,n0*n1])
    for policy in ("full","gate","adaptive"):
        for half in (0,1):
            segment = [r for r in rows if r["phase"]=="sample" and r["policy"]==policy and ((int(r["id"])-384)%300 >= 150)==bool(half)]
            out.writerow(["reads",f"{policy}-half{half}",sum(int(r["reads"]) for r in segment),len(segment)])
