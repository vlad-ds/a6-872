"""Verify the finite steps of Pro's F2 proof (the exact tree-chain lemma N <= 4(D+1)).

F2 matters because it is INDEPENDENT of the reset theorem: at delta=2 it kills every
filter cell that F1 does, so a proved F2 takes the unverified reset step 5.4 off the
critical path for a(6) >= 870.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from itertools import permutations
from collections import defaultdict, Counter
from components import rotclass, genloop, tau2, Q, shift

PERMS = list(permutations(range(1, 7)))
LG = defaultdict(list)
for p in PERMS:
    LG[genloop(p)].append(p)
LCL = {L: frozenset(rotclass(g) for g in gs) for L, gs in LG.items()}
loop_of = lambda z: genloop(tau2(z))

# TC1': audit the port equation itself, not just the resulting Q orbit.
# `src/port_theorem.py::test_L2` checks the underlying triple-level fact: the six
# loops through an oriented port triple have exactly one incidence-disjoint mate.
# Here we check its cut-state form used by F2: among all six exact-weight-3
# successors, that mate is uniquely Q(z), for every one of the 720 break states.
def metric_weight(source, target):
    for overlap in range(len(source) - 1, 0, -1):
        if source[-overlap:] == target[:overlap]:
            return len(source) - overlap
    return len(source)


port_successors = {
    z: tuple(w for w in PERMS if metric_weight(z, tau2(w)) == 3)
    for z in PERMS
}
assert {len(ws) for ws in port_successors.values()} == {6}
unique_disjoint, wrong_target = Counter(), []
for z, successors in port_successors.items():
    disjoint = [w for w in successors if not (LCL[loop_of(z)] & LCL[loop_of(w)])]
    unique_disjoint[len(disjoint)] += 1
    if disjoint != [Q(z)]:
        wrong_target.append((z, disjoint))
assert unique_disjoint == {1: 720}, unique_disjoint
assert not wrong_target, wrong_target[:1]
print("TC1' port equation: 720 states x 6 successors; exactly one class-disjoint")
print("     successor per state, always Q(z)")

# Traverse every admissible branch while accumulating the full boundary-loop
# incidence already used.  This checks the full-macro cap directly rather than
# inferring it merely from Q^4 = 1.
def full_macro_chain_cap(z, used_loops, used_classes):
    best = 1
    for w in port_successors[z]:
        boundary = loop_of(w)
        classes = LCL[boundary]
        if boundary in used_loops or classes & used_classes:
            continue
        best = max(
            best,
            1 + full_macro_chain_cap(
                w, used_loops | {boundary}, used_classes | classes
            ),
        )
    return best


chain_caps = Counter(
    full_macro_chain_cap(z, {loop_of(z)}, set(LCL[loop_of(z)]))
    for z in PERMS
)
assert chain_caps == {4: 720}, chain_caps
print(f"     all-branches full-macro chain caps: {dict(chain_caps)} (exact cap 4)")

# TC1: Q^4 = 1 with orbits of exactly 4 states, agreeing with the direct cap.
seen, sizes = set(), Counter()
for p in PERMS:
    if p in seen: continue
    o, z = 0, p
    while z not in seen:
        seen.add(z); o += 1; z = Q(z)
    sizes[o] += 1
assert sizes == {4: 180}, sizes
print(f"TC1  Q-orbits: {dict(sizes)}  -> full runs have length <= 4")

# no improper skip in a full component: genLoop(y), genLoop(shift y) share exactly 2 classes
sh = Counter(len(LCL[genloop(y)] & LCL[genloop(shift(y))]) for y in PERMS
             if genloop(y) != genloop(shift(y)))
assert set(sh) == {2}, sh
print(f"     improper-skip 4-cycle premise: shared classes {dict(sh)} for all 720")

# TC2: after four full components the next boundary loop shares >= 3 classes, so Delta_H >= 3
prof = Counter()
for z in PERMS:
    run = [z]
    for _ in range(3):
        run.append(Q(run[-1]))
    U = set().union(*(LCL[loop_of(w)] for w in run))
    assert len(U) == 20
    tail = run[-1][3:6]
    shares = sorted(len(LCL[loop_of((a, b) + tail + (c,))] & U)
                    for a, b, c in permutations([s for s in range(1, 7) if s not in tail]))
    prof[tuple(shares)] += 1
assert set(prof) == {(3, 3, 5, 5, 5, 5)}, prof
print(f"TC2  share profile after a 4-full run: {dict(prof)}  -> next component has Delta_H >= 3")

# Step 3 algebra: N <= 4m + t + 4 and D >= m + 2t give 4(D+1) - N >= 7t >= 0
for m in range(6):
    for t in range(m + 1):
        N, D = 4 * m + t + 4, m + 2 * t
        assert 4 * (D + 1) - N == 4 * D - 4 * m - t and 4 * D - 4 * m - t >= 7 * t >= 0
print("     step-3 counting: 4(D+1) - (4m+t+4) = 4D-4m-t >= 7t >= 0  for all m,t checked")

# A2: at j=0, kappa <= 4(Delta+e+1) against kappa = 24-4l+Delta gives 3*Delta+4*delta >= 20
for D, e, l in ((3, 1, 1), (3, 0, 2)):
    kap, bound = 24 - 4 * l + D, 4 * (D + e + 1)
    assert kap > bound, (D, e, l)
    print(f"A2   Delta={D} e={e} l={l}: kappa={kap} > {bound} -> DEAD "
          f"(3*Delta+4*delta = {3*D+4*(e+l)} < 20)")
print("\nall checkable steps of the F2 proof pass")

# --- F2 settles the BOTTOM of the ladder too, which retires the single-engine (0,1) --
print("\nF2 at delta<=1 (this is what makes rung:869 independent of any search):")
for lbl, D, e, l, j in (("(0,0) delta=0", 0, 0, 0, 0),
                        ("(1,0) delta=1", 0, 1, 0, 0),
                        ("(0,1) s=0    ", 5, 0, 1, 0),
                        ("(0,1) s=5    ", 0, 0, 1, 0)):
    kap, bound = 24 - 4 * l + D, 4 * (D + e + 1)
    assert kap > bound, lbl
    print(f"  {lbl}: kappa = {kap} > 4(Delta+e+1) = {bound}  -> DEAD "
          f"(3*Delta+4*delta = {3*D+4*(e+l)} < 20)")
print("  => every delta<=1 cell with j=0 dies by the verified A2 branch; only (1,0,j=1)")
print("     needs the A3 anomaly branch, which we have NOT verified.")
