"""Pro's j>=1 coverage theorem, tested rather than trusted.

Root one loop r_H per component.  S = classes selected THROUGH the roots, R = the rest.
There are exactly v - kappa = s - beta non-root loops, and every C in R has a selected
incidence to one of them.  So feasibility REQUIRES tau(R) <= s - beta, and any packing
with weight > s - beta is a non-lift certificate.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from itertools import permutations
from collections import defaultdict
from components import rotclass, genloop

PERMS = list(permutations(range(1, 7)))
LG = defaultdict(list)
for p in PERMS:
    LG[genloop(p)].append(p)
LOOPS = sorted(LG)
CLASSES = sorted({rotclass(p) for p in PERMS})
CID = {c: i for i, c in enumerate(CLASSES)}          # classes as INTEGER ids throughout
LCL = [frozenset(CID[rotclass(g)] for g in LG[L]) for L in LOOPS]
assert len(CLASSES) == 120 and all(len(s) == 5 for s in LCL) and len(LCL) == 144

def coverable_within(targets, limit, forbidden=frozenset()):
    """Can `targets` be covered by at most `limit` non-root marked loops?

    Depth-bounded on purpose: the theorem only ever asks tau(R) <= s - beta, and s is
    small on every open cell, so an exact minimum is never needed and an unbounded
    search is exponential.
    """
    by_class = {}
    for i, L in enumerate(LCL):
        if i in forbidden: continue
        for c in L & targets:
            by_class.setdefault(c, []).append(L & targets)
    def rec(rem, budget):
        if not rem: return True
        if budget == 0: return False
        c = min(rem)                       # branch on a fixed uncovered class: 6 options
        if len(rem) > 5 * budget: return False
        return any(rec(rem - s, budget - 1) for s in by_class.get(c, []))
    return rec(frozenset(targets), limit)


def min_cover(targets, cap=8, forbidden=frozenset()):
    """Smallest k <= cap with a k-loop cover, else cap+1 (meaning '> cap')."""
    for k in range(1, cap + 1):
        if coverable_within(targets, k, forbidden): return k
    return cap + 1

def max_independent(targets):
    """Largest subset of `targets` with no two classes in a common marked loop."""
    best = []
    def rec(pool, cur):
        if len(cur) + len(pool) <= len(best): return
        if not pool:
            if len(cur) > len(best): best[:] = cur
            return
        c = pool[0]
        rec([d for d in pool[1:] if not any(c in L and d in L for L in LCL)], cur + [c])
        rec(pool[1:], cur)
    rec(sorted(targets), [])
    return best

if __name__ == "__main__":
    print("sanity: the theorem's capacity is v - kappa = s - beta")
    for v, kap, s, b in ((27, 20, 7, 0), (29, 4, 25, 0), (25, 24, 1, 0)):
        assert v - kap == s - b
        print(f"   v={v} kappa={kap} -> non-root loops = {v-kap} = s-beta = {s-b}")
    print("\nWORST-CASE capacity check for the six delta=3 cells (all beta=0):")
    print("  a cell dies if its residual R needs more than s non-root loops.")
    print(f"  {'cell':<16} {'s':>2} {'capacity':>8} {'kill needs':>11}")
    for e, l, s in ((2,1,1),(2,1,2),(2,1,3),(1,2,1),(1,2,2),(1,2,4)):
        print(f"  ({e},{l}) s={s:<9} {s:>2} {s:>8} {'|R| cover > '+str(s):>11}")
    # How hard is it to be uncoverable?  Establish the design's global covering number.
    allc = frozenset(range(120))
    print(f"\ndesign fact: covering ALL 120 classes needs at least "
          f"{min_cover(allc)} marked loops (120/5 = 24 is the trivial bound)")

    # --- regression: the tool must reproduce the known j=0 kill ------------------
    import audit_pro_ties as A
    R = frozenset(c for c in range(120) if c not in A.cov)
    assert len(R) == 28
    assert min_cover(R, cap=10) == 8 > 7, "must reproduce tau(R)=8 > capacity 7"
    assert len(max_independent(R)) == 8, "eight-class certificate is the independent-set case"
    print("\nregression: (1,3,s=7,Delta=8) residual has |R|=28, tau(R)=8 > capacity 7 -> DEAD")
    print("            largest independent subset = 8, recovering Pro's eight-class certificate")
