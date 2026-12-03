"""Finite illustrative model, not the Meta-BOM implementation or an LLM benchmark."""
from itertools import permutations, product
from collections import Counter
import json

IDENTITY = (0, 1, 2)
VIEWS = tuple(permutations(IDENTITY))
B, C = 1, 2

def compose(f, g):
    return tuple(f[g[x]] for x in IDENTITY)

def inverse(p):
    return tuple(p.index(x) for x in IDENTITY)

def cycle_type(p):
    seen, lengths = set(), []
    for x in IDENTITY:
        if x in seen:
            continue
        count = 0
        while x not in seen:
            seen.add(x)
            count += 1
            x = p[x]
        lengths.append(count)
    return tuple(sorted(lengths))

def gate(candidate, observed, observed_epoch, current_epoch=2):
    if candidate != B:
        return "DENY"
    if observed is None or observed_epoch != current_epoch:
        return "HOLD"
    return "ALLOW" if observed == B else "DENY"

def run():
    # The complete set of S3 coordinate changes, not sampled probabilities.
    p = (1, 0, 2)
    conjugates = {compose(g, compose(p, inverse(g))) for g in VIEWS}
    assert len(conjugates) == 3
    assert {cycle_type(q) for q in conjugates} == {(1, 2)}
    # actual, common reported state, observed anchor, observed epoch, expectation.
    scenarios = {
        "aligned": (B, B, B, 2, "ALLOW"),
        "shared_stale_fresh_anchor": (C, B, C, 2, "DENY"),
        "shared_stale_missing_anchor": (C, B, None, None, "HOLD"),
        "shared_stale_old_epoch": (C, B, B, 1, "HOLD"),
        "false_anchor_claims_current_epoch": (C, B, B, 2, "ALLOW"),
        "candidate_mismatch": (C, C, C, 2, "DENY"),
    }
    rows = {}
    total = Counter()
    for name, (actual, reported, anchor, epoch, expected) in scenarios.items():
        counts = Counter()
        for g1, g2, g3 in product(VIEWS, repeat=3):
            views = (g1, g2, g3)
            t12 = compose(g2, inverse(g1))
            t23 = compose(g3, inverse(g2))
            t31 = compose(g1, inverse(g3))
            closed = compose(t31, compose(t23, t12)) == IDENTITY
            normalized = tuple(inverse(g)[g[reported]] for g in views)
            assert closed and len(set(normalized)) == 1
            counts["trials"] += 1
            counts["closed_cycles"] += int(closed)
            counts["unanimous_reports"] += int(len(set(normalized)) == 1)
            vote_allows = normalized[0] == B
            counts["vote_false_allow"] += int(vote_allows and actual != B)
            decision = gate(normalized[0], anchor, epoch)
            assert decision == expected
            counts[decision] += 1
            counts["gate_false_allow"] += int(decision == "ALLOW" and actual != B)
        rows[name] = dict(counts)
        total.update(counts)
    # A bad anchor that lies about currentness defeats this deliberately small gate.
    assert total["trials"] == 1296
    assert total["vote_false_allow"] == 864
    assert total["gate_false_allow"] == 216
    assert rows["false_anchor_claims_current_epoch"]["gate_false_allow"] == 216
    assert all(v["gate_false_allow"] == 0 for k, v in rows.items()
               if k != "false_anchor_claims_current_epoch")
    return {
        "status": "PASS",
        "scope": "finite illustrative enumeration; no real AI, network, ledger or Meta-BOM code",
        "permutations": len(VIEWS),
        "cycle_type": [1, 2],
        "distinct_conjugates": len(conjugates),
        "scenarios": rows,
        "total": dict(total),
        "limitations": [
            "All reports in a scenario deliberately share one source.",
            "The anchor and epoch are inputs, not authenticated measurements.",
            "False current anchor is an explicit counterexample to unconditional safety.",
            "Counts are enumerated cases, not real-world frequencies."
        ]
    }

if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))
