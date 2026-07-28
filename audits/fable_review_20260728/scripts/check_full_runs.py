"""Decisive check for whether the 'run of full components <= 4' step of the
tree-chain lemma (F2) needs the unproved Q-chain relation, or already holds
over the FULL abstract successor space (all port-equation candidates).

Abstract full-macro chain space (paper Appendix E.1, g=0 only):
  state = (z, used_classes); successor z' must satisfy I(z')=O(z) (6 candidates:
  remaining 3 symbols in positions 1,2,6) and Inc(Lambda(z')) disjoint from used.
"""
import sys, pathlib
sys.path.insert(0, "/Volumes/TOSHIBA/superperm_a6_872_handoff_20260728/a6-872-proof/a6_872_proof_package/src")
from itertools import permutations
from collections import defaultdict, Counter
from components import rotclass, genloop, tau2, Q, shift

PERMS = list(permutations(range(1, 7)))
LG = defaultdict(list)
for p in PERMS:
    LG[genloop(p)].append(p)
LCL = {L: frozenset(rotclass(g) for g in gs) for L, gs in LG.items()}
lam = lambda z: genloop(shift(z))   # boundary loop Lambda(z)

# sanity: Lambda(z) == genloop(tau2(z))?
assert all(genloop(shift(z)) == genloop(tau2(z)) for z in PERMS)

def successors(z):
    O = z[3:6]
    rest = [s for s in range(1, 7) if s not in O]
    out = []
    for a, b, c in permutations(rest):
        zp = (a, b) + O + (c,)
        out.append(zp)
    return out

# Q1: among the 6 port-equation successors of z, which have boundary-loop
# support disjoint from Inc(Lambda(z))? Is Q(z) always one of them / the only one?
cnt = Counter()
q_always = True
q_only = True
for z in PERMS:
    sup = LCL[lam(z)]
    ok = [zp for zp in successors(z) if not (LCL[lam(zp)] & sup)]
    cnt[len(ok)] += 1
    if Q(z) not in ok:
        q_always = False
    if any(zp != Q(z) for zp in ok):
        q_only = False
print("disjoint-successor counts over 720 states:", dict(cnt))
print("Q(z) always admissible:", q_always, " Q(z) the ONLY admissible:", q_only)

# Q2: max run length of full macros in the abstract space, over ALL branches
# (not just Q-runs), with cumulative used-class disjointness.
best = 0
def dfs(z, used, depth):
    global best
    best = max(best, depth)
    if depth >= 7:  # safety cap
        return
    for zp in successors(z):
        s2 = LCL[lam(zp)]
        if s2 & used:
            continue
        dfs(zp, used | s2, depth + 1)

for z in PERMS:
    dfs(z, frozenset(LCL[lam(z)]), 1)
print("max full-macro chain length over all branches:", best, "(paper: M(0) = 4)")
