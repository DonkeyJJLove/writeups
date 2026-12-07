"""Drugi odczyt po odzyskaniu dostępności i osobny pomiar łączny."""
import csv
import gzip
import random
from time import perf_counter_ns
from badanie import OUT, Mandates, decide, train

with gzip.open(OUT / "proby.csv.gz","rt") as f:
    data = [r for r in csv.DictReader(f) if r["phase"]=="sample" and r["policy"]=="adaptive"]
def restore(r):
    return int(r["age"]), int(r["context"]), tuple(c=="1" for c in r["pre_changes"]), tuple(c=="1" for c in r["unavailable"])
histories = [restore(r) for r in data]
token = Mandates.issue()
model = train()
with (OUT/"rewalidacja.csv").open("w") as f:
    w=csv.writer(f)
    w.writerow(["id","decision","allowed","reads","ns"])
    for r,h in zip(data,histories):
        if r["decision"]=="UNKNOWN":
            start=perf_counter_ns()
            answer,reads=decide("adaptive",token,(*h[:3],(False,False,False)),model)
            duration=perf_counter_ns()-start
            assert (answer=="ALLOW")==bool(int(r["allowed"]))
            w.writerow([r["id"],answer,r["allowed"],reads,duration])
with (OUT/"czas-serii.csv").open("w") as f:
    w=csv.writer(f)
    w.writerow(["block","policy","ns","effects"])
    rng=random.Random(716)
    for block in range(12):
        policies=["full","gate","adaptive"]
        rng.shuffle(policies)
        for policy in policies:
            start=perf_counter_ns()
            learned=train() if policy=="adaptive" else {}
            receipt=[]
            for h in histories:
                decision,reads=decide(policy,token,h,learned)
                if decision=="ALLOW":
                    receipt.append("mark")
            w.writerow([block,policy,perf_counter_ns()-start,len(receipt)])
