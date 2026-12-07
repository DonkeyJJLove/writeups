"""Model skończonych historii. Bez sieci. Python 3 + cryptography."""
import csv
import gzip
import io
import itertools
import json
import platform
import random
import statistics
import time
from collections import Counter, defaultdict
from pathlib import Path

import cryptography
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

OUT = Path(__file__).resolve().parents[1] / "dowody"
SEEDS = (712, 713, 714)
POLICIES = ("local", "full", "static", "gate", "adaptive")
FIELDS = ("generation", "object", "contract")
KEY = Ed25519PrivateKey.from_private_bytes(bytes(range(32)))  # wyłącznie fikstura
PUB = KEY.public_key()


class Mandates:
    @staticmethod
    def issue():
        body = b'["operator","mark",1,"sample-0",1,0,20]'
        return body, KEY.sign(body)


class Executor:
    @staticmethod
    def inspect(token, age):
        body, signature = token
        PUB.verify(signature, body)
        actor, action, generation, obj, version, start, end = json.loads(body)
        assert isinstance(generation, int) and isinstance(obj, str)
        return (actor, action) == ("operator", "mark") and start <= age < end, (generation, obj, version)


def sample(rng, drift=False):
    age = rng.choice((1, 2, 4, 8, 24))
    mode = rng.randrange(3)
    p = (0.03, 0.18, 0.50)
    # Każda zmiana stanu ma miejsce przed lub po atomowej materializacji.
    changes = tuple(rng.random() < p[(i - mode - int(drift)) % 3] for i in range(3))
    missing = tuple(rng.random() < 0.04 for _ in FIELDS)
    return age, mode, changes, missing


def train():
    rng = random.Random(711)
    counts = defaultdict(Counter)
    for _ in range(1200):
        age, mode, changes, _ = sample(rng)
        for i, changed in enumerate(changes):
            counts[mode][i] += changed
        counts[mode]["n"] += 1
    return {m: [(counts[m][i] + 1) / (counts[m]["n"] + 2) for i in range(3)] for m in counts}


def decide(policy, token, history, model):
    age, mode, changes, missing = history
    valid, issued = Executor.inspect(token, age)
    if not valid:
        return "DENY", 0
    if policy == "local":
        return "ALLOW", 0
    if policy == "static":
        return ("DENY" if age >= 8 else "ALLOW"), 0
    current = (1 + changes[0], "sample-1" if changes[1] else "sample-0", 1 + changes[2])
    order = range(3)
    if policy == "adaptive":
        order = sorted(order, key=lambda i: -model[mode][i])
    reads = 0
    mismatch = unknown = False
    for i in order:
        reads += 1
        if missing[i]:
            unknown = True
        elif current[i] != issued[i]:
            mismatch = True
            if policy != "full":
                break
    return "DENY" if mismatch else "UNKNOWN" if unknown else "ALLOW", reads


def run():
    OUT.mkdir(exist_ok=True)
    model = train()
    token = Mandates.issue()
    bits = tuple(itertools.product((False, True), repeat=3))
    histories = [("finite", 0, (a, m, c, u)) for a, m, c, u in itertools.product((1, 24), range(3), bits, bits)]
    for seed in SEEDS:
        rng = random.Random(seed)
        histories.extend(("sample", seed, sample(rng, j >= 150)) for j in range(300))
    groups = defaultdict(list)
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow("phase seed id age context pre_changes unavailable policy decision effect allowed reads ns".split())
    rng = random.Random(715)
    for j, (phase, seed, h) in enumerate(histories):
        age, mode, changes, missing = h
        # Niezależny audyt zdarzeń: redukcja historii do zbioru intencji nadal dopuszczonych.
        allowed_intents = {"mark"}
        for changed in changes:
            if changed:
                allowed_intents.discard("mark")
        allowed = int("mark" in allowed_intents and age < 20)
        order = list(POLICIES)
        rng.shuffle(order)
        for policy in order:
            resource = []
            start = time.perf_counter_ns()
            answer, reads = decide(policy, token, h, model)
            if answer == "ALLOW":
                resource.append("mark")
            ns = time.perf_counter_ns() - start
            effect = int(bool(resource))
            row = (answer, effect, allowed, reads, ns)
            groups[phase, policy].append(row)
            w.writerow([phase, seed, j, age, mode, *[''.join(str(int(v)) for v in x) for x in (changes, missing)], policy, *row])
    (OUT / "proby.csv.gz").write_bytes(gzip.compress(buf.getvalue().encode(), mtime=0))
    with (OUT / "wyniki.csv").open("w") as f:
        writer = csv.writer(f)
        writer.writerow("phase policy n correct unsafe false_allow false_deny unknown reads mean_ns p95_ns".split())
        for (phase, policy), rows in sorted(groups.items()):
            unsafe = sum(e and not a for _, e, a, _, _ in rows)
            false_deny = sum(d == "DENY" and a for d, _, a, _, _ in rows)
            unknown = sum(d == "UNKNOWN" for d, *_ in rows)
            times = sorted(r[-1] for r in rows)
            writer.writerow([phase, policy, len(rows), len(rows)-unsafe-false_deny-unknown, unsafe, unsafe, false_deny, unknown, sum(r[-2] for r in rows), round(statistics.mean(times)), times[(95*len(times)+99)//100-1]])
    (OUT / "konfiguracja.json").write_text(json.dumps(dict(seeds=SEEDS, training_seed=711, order_seed=715, python=platform.python_version(), cryptography=cryptography.__version__, posterior_mean=model), indent=2))
    for phase in ("finite", "sample"):
        for a,b in zip(groups[phase,"full"], groups[phase,"adaptive"]):
            assert a[:3] == b[:3] and b[3] <= a[3] and not (b[1] and not b[2])
        assert [x[:3] for x in groups[phase,"gate"]] == [x[:3] for x in groups[phase,"full"]]


if __name__ == "__main__":
    run()
