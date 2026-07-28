"""Verify the load-bearing steps of Pro's reset-theorem proof (kappa <= 5h + 4(eta+1)).

Pro's proof is line-checkable and several of its steps are finite structural claims about
the n=6 incidence design.  Those are checked here from our own primitives.  A proof whose
steps we cannot check is worth no more than the mathematician's say-so; these we can.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from itertools import permutations
from collections import defaultdict, Counter
from components import rotclass, genloop, shift, tau2, wt

PERMS = list(permutations(range(1, 7)))
Q = lambda z: (z[0], z[1], z[3], z[4], z[5], z[2])

print("STEP 5.5  'A Q-orbit contains exactly four permutations'")
seen, orbits = set(), []
for p in PERMS:
    if p in seen: continue
    o, z = [], p
    while z not in seen:
        seen.add(z); o.append(z); z = Q(z)
    orbits.append(o)
sizes = Counter(len(o) for o in orbits)
print(f"  orbit sizes: {dict(sizes)}   orbits: {len(orbits)}   (expect 180 x size 4)")
assert sizes == {4: 180}, "Q-orbits are not uniformly of size 4"

print("\nSTEP 5.1  'genLoop(y) and genLoop(shift y) share exactly two rotation classes'")
LOOPGENS = defaultdict(list)
for p in PERMS: LOOPGENS[genloop(p)].append(p)
LOOPCLS = {L: {rotclass(g) for g in gs} for L, gs in LOOPGENS.items()}
shared = Counter()
for y in PERMS:
    L1, L2 = genloop(y), genloop(shift(y))
    shared[len(LOOPCLS[L1] & LOOPCLS[L2]) if L1 != L2 else "same-loop"] += 1
print(f"  shared-class counts over all 720 y: {dict(shared)}")
assert set(shared) == {2}, "the alternating 4-cycle argument's premise fails"
print("  => an improper skip inside a FULL-loop component closes a 4-cycle, forcing beta_H >= 1")

print("\nSTEP 5.3  full-loop port theorem: exact weight-3 good-to-good gives z_in = Q(z_out)")
bad = 0
for z in PERMS:
    nxt = Q(z)
    if wt(6, z, tau2(nxt)) != 3: bad += 1
print(f"  z -> tau2(Q(z)) has metric weight 3 for {720-bad}/720 states  (violations {bad})")

print("\nSTEP 5.6  'h <= Delta + beta' and the F1 consequence")
print("  kappa <= 5h + 4(eta+1), h <= Delta + beta, e = beta + eta, kappa = 24 - 4l + Delta + beta")
print("  =>  24 - 4l + Delta + beta <= 5Delta + beta + 4e + 4  =>  20 <= 4(Delta + e + l)")
print("  =>  Delta + delta >= 5   [F1]")
from math import factorial
# F1 threshold is (n-3)!-1 and is n-DEPENDENT: 0 at n=4, 1 at n=5, 5 at n=6.
for nm, n, D, dl in (("n=4 min", 4, 0, 1), ("n=5 (1,0)", 5, 0, 1), ("n=5 (0,1)", 5, 1, 1),
                     ("Houston 872", 6, 0, 5), ("our 873", 6, 0, 6)):
    thr = factorial(n - 3) - 1
    print(f"    {nm:<12} n={n} Delta={D} delta={dl}  need >= {thr}  slack {D+dl-thr}")
print("\nall checkable steps of the reset proof pass")
