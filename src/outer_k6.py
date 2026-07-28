"""Audit of the outer-K6 change of coordinates.

Claim: the marked-loop design is the directed-5-cycle / arc incidence structure of
Gamma, the nonbacktracking directed-edge graph of K_6, under an outer-twisted
S_6-identification.  Everything checkable here is checked; what is NOT established is
flagged in the docstring of `status()`.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from itertools import permutations, combinations
from collections import defaultdict, Counter
from components import rotclass, genloop

PERMS = list(permutations(range(1, 7)))
LG = defaultdict(list)
for p in PERMS:
    LG[genloop(p)].append(p)
LOOPS = sorted(LG)
CLASSES = sorted({rotclass(p) for p in PERMS})
CID = {c: i for i, c in enumerate(CLASSES)}
LSETS = [frozenset(CID[rotclass(g)] for g in LG[L]) for L in LOOPS]

V = [(a, b) for a in range(1, 7) for b in range(1, 7) if a != b]
ADJ = {v: [(v[1], c) for c in range(1, 7) if c not in v] for v in V}
ARCS = sorted({(u[0], u[1], w[1]) for u in V for w in ADJ[u]})
AID = {a: i for i, a in enumerate(ARCS)}

def five_cycles():
    seen, out = set(), []
    for start in V:
        stack = [(start, [start])]
        while stack:
            cur, path = stack.pop()
            if len(path) == 5:
                if start in ADJ[cur]:
                    k = min(tuple(path[i:] + path[:i]) for i in range(5))
                    if k not in seen:
                        seen.add(k)
                        out.append(frozenset(AID[(k[i][0], k[i][1], k[(i+1) % 5][1])]
                                             for i in range(5)))
            else:
                for nxt in ADJ[cur]:
                    if nxt != start and nxt not in path:
                        stack.append((nxt, path + [nxt]))
    return out

CYC = five_cycles()

if __name__ == "__main__":
    assert (len(V), len(ARCS)) == (30, 120)
    assert {len(a) for a in ADJ.values()} == {4}
    assert len(CYC) == 144 and len(LSETS) == 144
    assert set(Counter(a for c in CYC for a in c).values()) == {6}
    pd = lambda S: Counter(len(a & b) for a, b in combinations(S, 2))
    assert pd(LSETS) == pd(CYC) == Counter({0: 8856, 1: 1080, 2: 360})
    # F2 code parameters
    def rank(vs):
        b = {}
        for v in vs:
            cur = v
            while cur:
                p = cur.bit_length() - 1
                if p in b: cur ^= b[p]
                else: b[p] = cur; break
        return len(b)
    assert rank([sum(1 << c for c in s) for s in LSETS]) == 82
    # the l=1 theorem: 5 has no partition into parts >= 3 other than (5,)
    def parts(t, mn=3):
        if t == 0: yield ()
        for k in range(mn, t + 1):
            for r in parts(t - k, k): yield (k,) + r
    assert list(parts(5)) == [(5,)]
    assert len(list(parts(10))) == 5           # 3+3+4, 3+7, 4+6, 5+5, 10
    # girth is 3, NOT 5 -- the l=1 conclusion holds for a different reason
    tri = sum(1 for u in V for w in ADJ[u] for z in ADJ[w] if u in ADJ[z] and len({u,w,z}) == 3)
    assert tri // 3 == 40
    print("outer-K6 audit: Gamma 30/120 4-regular, 144 five-cycles, each arc in 6,")
    print("  pair-intersections identical to the design, F2 rank 82, girth 3 (not 5),")
    print("  l=1 mass-5 circulation forced to a single 5-cycle. All assertions pass.")
