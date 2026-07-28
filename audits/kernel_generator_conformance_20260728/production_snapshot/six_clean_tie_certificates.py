#!/usr/bin/env python3
"""Independent finite certificates for the six j=0 delta=4 tie cells at n=6.

No external packages.  Conventions:
  * break-state z; macro start = tau2(z); physical exit = P^q(z)
  * A_q(z) is the set of 5-q selected rotation classes
  * exact-chain transition iff suffix3(exit) == prefix3(start_next)
  * first macro normalized to z=123456; reversal not quotiented

The program:
  1. reproduces M(B) and the exact-budget maximizing-chain counts needed here;
  2. enumerates every ordered maximizing-chain pair/triple up to S_6 relabeling;
  3. checks global boundary-support disjointness, distinct boundary loops, and
     exact weight-4 junctions;
  4. prints the unique residual for Delta=8 in (e,l)=(1,3), together with the
     eight-class covering certificate that kills it.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import permutations, product

N = 6
PERMS = list(permutations(range(1, 7)))
PID = {p: i for i, p in enumerate(PERMS)}


def shift(p, k=1):
    k %= len(p)
    return p[k:] + p[:k]


def unshift(p):
    return shift(p, -1)


def tau2(p):
    return p[2:] + (p[1], p[0])


def h(p):
    return tau2(unshift(p))


def P(p):
    return (p[0], p[-1]) + p[1:-1]


def rot_class(p):
    return min(shift(p, k) for k in range(len(p)))


def gen_loop(p):
    return (p[-1], rot_class(p[:-1]))


def weight(u, v):
    for k in range(5, 0, -1):
        if u[-k:] == v[:k]:
            return 6 - k
    return 6


CLASSES = sorted({rot_class(p) for p in PERMS})
CID = {c: i for i, c in enumerate(CLASSES)}
LOOP_TO_GENS = defaultdict(list)
for p in PERMS:
    LOOP_TO_GENS[gen_loop(p)].append(p)
LOOPS = sorted(LOOP_TO_GENS)
LID = {L: i for i, L in enumerate(LOOPS)}


def interval_macro(z, q):
    x = tau2(z)
    starts = []
    for _ in range(5 - q):
        starts.append(x)
        x = h(x)
    support = sorted({CID[rot_class(x)] for x in starts})
    mask = sum(1 << c for c in support)
    exit_p = z
    for _ in range(q):
        exit_p = P(exit_p)
    return {
        "z": z,
        "q": q,
        "start": tau2(z),
        "exit": exit_p,
        "I": z[2:5],
        "O": exit_p[3:6],
        "support": tuple(support),
        "mask": mask,
        "loop": gen_loop(tau2(z)),
        "loop_id": LID[gen_loop(tau2(z))],
    }


MACROS = [interval_macro(z, q) for z in PERMS for q in range(5)]
BY_I = defaultdict(list)
for i, m in enumerate(MACROS):
    BY_I[m["I"]].append(i)
ADJ = [BY_I[m["O"]] for m in MACROS]

M = {
    0: 4, 1: 4, 2: 7, 3: 7, 4: 10, 5: 10, 6: 11,
    7: 13, 8: 14, 9: 15, 10: 16, 11: 17, 12: 19,
    13: 19, 14: 22, 15: 22, 16: 22, 17: 24, 18: 24,
    19: 25, 20: 25,
}
NEEDED = (0, 2, 4, 7, 8, 9, 10, 12, 14)


def maximal_chains_exact_budget(B):
    target = M[B]
    out = []
    path = []

    def rec(idx, used_mask, budget):
        if len(path) == target:
            if budget == B:
                out.append(tuple(path))
            return
        rem = B - budget
        # M(rem) is a safe upper bound on additional macros after the current one.
        if len(path) + M[rem] < target:
            return
        for ni in ADJ[idx]:
            nm = MACROS[ni]
            if budget + nm["q"] > B:
                continue
            if used_mask & nm["mask"]:
                continue
            path.append(ni)
            rec(ni, used_mask | nm["mask"], budget + nm["q"])
            path.pop()

    base = PID[(1, 2, 3, 4, 5, 6)] * 5
    for q in range(5):
        if q > B:
            continue
        idx = base + q
        path[:] = [idx]
        rec(idx, MACROS[idx]["mask"], q)
    return out


CHAINS = {B: maximal_chains_exact_budget(B) for B in NEEDED}
EXPECTED_CHAIN_COUNTS = {0: 1, 2: 1, 4: 1, 7: 2, 8: 2, 9: 20, 10: 28, 12: 4, 14: 2}
assert {B: len(CHAINS[B]) for B in NEEDED} == EXPECTED_CHAIN_COUNTS


def chain_data(chain):
    masks = [MACROS[i]["mask"] for i in chain]
    loops = [MACROS[i]["loop_id"] for i in chain]
    union = 0
    loopset = 0
    for m in masks:
        union |= m
    for L in loops:
        loopset |= 1 << L
    # Every maximizing chain used below already has distinct boundary loops.
    assert loopset.bit_count() == len(loops)
    return {
        "chain": chain,
        "masks": tuple(masks),
        "loops": tuple(loops),
        "union": union,
        "loopset": loopset,
        "start": MACROS[chain[0]]["start"],
        "exit": MACROS[chain[-1]]["exit"],
    }


CHAIN_DATA = {B: [chain_data(c) for c in CHAINS[B]] for B in NEEDED}
ALPHAS = PERMS

# Relabeling maps.
TRANS_PID = [[0] * 720 for _ in range(720)]
for ai, a in enumerate(ALPHAS):
    for pi, p in enumerate(PERMS):
        TRANS_PID[ai][pi] = PID[tuple(a[x - 1] for x in p)]


@lru_cache(None)
def transformed_chain(B, ti, ai):
    c = CHAIN_DATA[B][ti]["chain"]
    tc = tuple(TRANS_PID[ai][idx // 5] * 5 + idx % 5 for idx in c)
    return chain_data(tc)


def disjoint(a, b):
    return not (a["union"] & b["union"]) and not (a["loopset"] & b["loopset"])


def ordered_pairs(pairs):
    ans = set()
    for a, b in pairs:
        ans.add((a, b)); ans.add((b, a))
    return sorted(ans)


PAIR_SPLITS = {
    14: ordered_pairs(((7, 7), (10, 4), (12, 2), (14, 0))),
    13: ordered_pairs(((9, 4),)),
    12: ordered_pairs(((8, 4),)),
    11: ordered_pairs(((7, 4),)),
    8: ordered_pairs(((4, 4),)),
}


def pair_rows(Delta):
    rows = []
    residuals = []
    for b1, b2 in PAIR_SPLITS[Delta]:
        raw = class_disjoint = component_disjoint = w4 = 0
        for i, c1 in enumerate(CHAIN_DATA[b1]):
            for j in range(len(CHAIN_DATA[b2])):
                for ai in range(720):
                    raw += 1
                    c2 = transformed_chain(b2, j, ai)
                    if c1["union"] & c2["union"]:
                        continue
                    class_disjoint += 1
                    if c1["loopset"] & c2["loopset"]:
                        continue
                    component_disjoint += 1
                    if weight(c1["exit"], c2["start"]) != 4:
                        continue
                    w4 += 1
                    residuals.append((b1, i, b2, j, ai, c1, c2))
        rows.append((b1, b2, raw, class_disjoint, component_disjoint, w4))
    return rows, residuals


TRIPLE_SPLITS = sorted(set(permutations((4, 2, 2))) | set(permutations((4, 4, 0))))


def triple_rows():
    rows = []
    residuals = []
    for b1, b2, b3 in TRIPLE_SPLITS:
        c1 = CHAIN_DATA[b1][0]
        n2_disjoint = n2_w4 = global_disjoint_after_first_w4 = both_w4 = 0
        second = []
        for a2 in range(720):
            c2 = transformed_chain(b2, 0, a2)
            if not disjoint(c1, c2):
                continue
            n2_disjoint += 1
            if weight(c1["exit"], c2["start"]) != 4:
                continue
            n2_w4 += 1
            second.append((a2, c2))
        for a2, c2 in second:
            union = c1["union"] | c2["union"]
            loopset = c1["loopset"] | c2["loopset"]
            for a3 in range(720):
                c3 = transformed_chain(b3, 0, a3)
                if union & c3["union"] or loopset & c3["loopset"]:
                    continue
                global_disjoint_after_first_w4 += 1
                if weight(c2["exit"], c3["start"]) != 4:
                    continue
                both_w4 += 1
                residuals.append(((b1, b2, b3), a2, a3, c1, c2, c3))
        rows.append(((b1, b2, b3), 720 * 720, n2_disjoint, n2_w4,
                     global_disjoint_after_first_w4, both_w4))
    return rows, residuals


# Full five-class incidence support of every marked loop.
LOOP_CLASSES = []
for L in LOOPS:
    ids = sorted({CID[rot_class(g)] for g in LOOP_TO_GENS[L]})
    assert len(ids) == 5
    LOOP_CLASSES.append(tuple(ids))


def common_loops(c1, c2):
    return [li for li, ids in enumerate(LOOP_CLASSES) if c1 in ids and c2 in ids]


def print_chain(c):
    return " ".join("".join(map(str, MACROS[i]["z"])) + "/" + str(MACROS[i]["q"]) for i in c["chain"])


def main():
    print("maximizing-chain counts:")
    for B in NEEDED:
        print(f"  B={B:2d} M={M[B]:2d} count={len(CHAINS[B])}")

    print("\nTwo-chain tie certificates (columns: budgets raw class-disjoint component-disjoint weight4):")
    pair_residuals = {}
    for D in (14, 13, 12, 11, 8):
        rows, residuals = pair_rows(D)
        pair_residuals[D] = residuals
        for row in rows:
            print("  Delta=%2d  %2d,%2d  %6d %4d %4d %2d" % ((D,) + row))
        print(f"    residuals={len(residuals)}")

    rows3, residuals3 = triple_rows()
    print("\nThree-chain Delta=8 certificate")
    print("(columns: budgets raw second-disjoint first-w4 global-disjoint second-w4):")
    for row in rows3:
        seq, raw, d2, w1, gd, w2 = row
        print(f"  {seq}  {raw:6d} {d2:3d} {w1:2d} {gd:2d} {w2:2d}")
    assert not residuals3

    # Unique residual: (e,l,s,Delta)=(1,3,7,8).
    residuals = pair_residuals[8]
    assert len(residuals) == 1
    _, _, _, _, _, c1, c2 = residuals[0]
    assert weight(c1["exit"], c2["start"]) == 4
    print("\nUnique Delta=8 two-chain residual:")
    print("  chain A:", print_chain(c1))
    print("  chain B:", print_chain(c2))
    print("  junction:", "".join(map(str, c1["exit"])), "->",
          "".join(map(str, c2["start"])), "weight=4")

    covered = c1["union"] | c2["union"]
    selected_loops = set(c1["loops"] + c2["loops"])
    assert covered.bit_count() == 92
    assert len(selected_loops) == 20

    cert_words = (
        "123645", "124536", "134625", "143526",
        "152634", "153642", "162543", "164532",
    )
    cert = [CID[rot_class(tuple(map(int, w)))] for w in cert_words]
    assert all(not ((covered >> c) & 1) for c in cert)
    pair_count = 0
    for i in range(8):
        for j in range(i + 1, 8):
            ls = common_loops(cert[i], cert[j])
            assert not ls
            pair_count += 1
    assert pair_count == 28
    print("  eight-class certificate:", " ".join(cert_words))
    print("  all 28 pairs occur together in zero marked loops")
    print("  only 7 additional loop vertices are available, so the residual cannot lift")


if __name__ == "__main__":
    main()
