"""Odtwarza wtórną analizę statystyczną z opublikowanego CSV.
Nie uruchamia solvera, nie generuje kluczy ani nie wykonuje sieciowych odczytów.
Python 3.10+; wyłącznie biblioteka standardowa.
"""
import csv
import io
import json
import math
import random
from collections import defaultdict
from pathlib import Path

PAIRS = (("recursive_v2", "min_step"),
         ("min_step", "regime_fixed"),
         ("recursive_v2", "regime_fixed"))
SEED = 20261206
B = 100000

def quantile(xs, p):
    j = (len(xs) - 1) * p
    k = int(j)
    return xs[k] + (j-k) * (xs[min(k+1,len(xs)-1)]-xs[k])

def saving(log_ratios):
    return 1-math.exp(math.fsum(log_ratios)/len(log_ratios))

def analyze(raw_csv):
    rows = list(csv.DictReader(io.StringIO(raw_csv)))
    assert len(rows)==72, "Expected 72 paired records"
    seen=set()
    runs={}
    case_pairs=defaultdict(set)
    for r in rows:
        series=int(r["series"]); bits=int(r["bits"])
        case=(series,r["case"],bits)
        pair=(r["candidate"],r["reference"])
        assert series in (1,2) and bits in (200,220) and pair in PAIRS
        assert (case,pair) not in seen
        seen.add((case,pair)); case_pairs[case].add(pair)
        assert r["schedule_diff"] in ("0","1") and r["matrix_equal"] in ("0","1")
        for side in ("candidate","reference"):
            seconds=float(r[side+"_seconds"])
            batches=int(r[side+"_batches"])
            checkpoints=int(r[side+"_checkpoints"])
            assert math.isfinite(seconds) and seconds>0 and batches>=0 and checkpoints>=0
            key=(case,r[side])
            value=(seconds,batches,checkpoints)
            assert key not in runs or runs[key]==value, "Inconsistent repeated run"
            runs[key]=value
    assert len(case_pairs)==24 and len(runs)==72
    assert all(v==set(PAIRS) for v in case_pairs.values())
    assert all(sum(c[0]==s and c[2]==b for c in case_pairs)==6 for s in (1,2) for b in (200,220))
    out=[]
    for candidate,reference in PAIRS:
        rr=[r for r in rows if (r["candidate"],r["reference"])==(candidate,reference)]
        rr.sort(key=lambda r:(int(r["series"]),int(r["bits"]),r["case"]))
        strata=defaultdict(list)
        for r in rr:
            strata[(int(r["series"]),int(r["bits"]))].append(math.log(float(r["candidate_seconds"])/float(r["reference_seconds"])))
        z=[v for g in strata.values() for v in g]
        rng=random.Random(SEED)
        bs=[]
        for _ in range(B):
            bs.append(saving([rng.choice(g) for g in strata.values() for __ in g]))
        bs.sort()
        w=sum(float(r["candidate_seconds"])<float(r["reference_seconds"]) for r in rr)
        l=sum(float(r["candidate_seconds"])>float(r["reference_seconds"]) for r in rr)
        n=w+l
        p=min(1.,2*sum(math.comb(n,k) for k in range(min(w,l)+1))/2**n) if n else 1.
        out.append(dict(candidate=candidate,reference=reference,pairs=len(rr),geometric_saving=saving(z),
                        bootstrap_percentile_95=[quantile(bs,.025),quantile(bs,.975)],wins=w,losses=l,ties=len(rr)-n,
                        sign_test_two_sided=p,schedule_diff=sum(int(r["schedule_diff"]) for r in rr),
                        matrix_equal=sum(int(r["matrix_equal"]) for r in rr),
                        by_series={str(s):saving([x for (ss,b),g in strata.items() if ss==s for x in g]) for s in (1,2)}))
    totals={}
    for policy in ("regime_fixed","min_step","recursive_v2"):
        values=[v for (c,p),v in runs.items() if p==policy]
        totals[policy]={"runs":len(values),"seconds":math.fsum(v[0] for v in values),"batches":sum(v[1] for v in values),"checkpoints":sum(v[2] for v in values)}
    return {"scope":"retrospective exploratory reanalysis; conditional on audited complete pairs",
            "seed":SEED,"bootstrap_replicates":B,"distinct_case_labels":len(case_pairs),"runs":len(runs),
            "pairs":out,"policy_totals":totals}

if __name__=="__main__":
    data=Path(__file__).with_name("gnfs_v4_pairs.csv").read_text(encoding="utf-8")
    print(json.dumps(analyze(data),ensure_ascii=False,indent=2,sort_keys=True))
