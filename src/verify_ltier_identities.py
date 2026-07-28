"""The finite steps of thm:s1-proper, lemma:pro-L2 and lemma:H2-prime.

Each of those lemmas is a short structural argument whose every non-logical
step is a finite identity over the 720 permutations.  This file machine-checks
all of them, in the style of verify_reset_proof.py: what remains of each lemma
after these checks is only the assembling prose, quoted in the docstrings.

thm:s1-proper (full argument; every step below is either checked here or is
two lines of counting):
    s = sum_C (deg C - 1) = 1, so exactly one class vertex has degree 2 and
    none has degree 3.  An improper weight-2 transition from exit u skips
    y = shift(u) and lands at t = shift^2(u).  Sections A/B/C prove: those are
    three DISTINCT permutations in ONE rotation class lying on three DISTINCT
    marked loops, unless t coincides with the block's already-visited start.
    All 720 permutations are visited, so all three incidences are selected:
    deg(C) >= 3, surplus >= 2 -- contradiction with s = 1.  Hence every
    weight-2 transition is proper (Section A: {tau2, shift^2} exhaust weight
    2).  A cycle in the bipartite graph D alternates class/loop vertices and
    needs two class vertices of degree >= 2, so beta = 0.  And
    sum_H (L_H - 1) = v - kappa = s - beta = 1 gives exactly one two-loop
    component.  This argument is METRIC (no canonicalization anywhere).

lemma:pro-L2 / lemma:H2-prime (finite steps only): the cycle-closing
construction uses Section D (genLoop(tau2 x) = genLoop(shift x), so the
forced-proper successor h(z) = tau2(unshift z) lies on z's loop) and Section
C (the flag (C, L) determines its generator uniquely, so the closing edge is
selected only at z's visit).  The remaining content of those two lemmas is
the chronological argument itself plus the old-skip property of the
first-occurrence normal form -- see verify_first_occurrence.py and the audit
report.
"""
import sys
from itertools import permutations

FAIL = []


def check(cond, msg):
    print(f"  [{'ok  ' if cond else 'FAIL'}] {msg}")
    if not cond:
        FAIL.append(msg)


N = 6
PERMS = [tuple(p) for p in permutations(range(1, N + 1))]


def rotclass(t):
    return min(t[i:] + t[:i] for i in range(len(t)))


def genloop(s):
    return (s[-1], rotclass(s[:-1]))


def shift(x):
    return x[1:] + x[:1]


def unshift(x):
    return x[-1:] + x[:-1]


def tau2(x):
    return x[2:] + (x[1], x[0])


def wt(p, q):
    for w in range(1, N + 1):
        if p[w:] == q[:N - w]:
            return w
    return N


def main():
    print("Section A -- weight-2 exhaustiveness")
    ok_ne = all(tau2(u) != shift(shift(u)) for u in PERMS)
    check(ok_ne, "tau2(u) != shift^2(u) always: proper and improper skip are distinct")
    full = all({q for q in PERMS if wt(u, q) == 2} == {tau2(u), shift(shift(u))}
               for u in PERMS)
    check(full, "full 720 x 720 scan: the weight-2 successor set of every u is "
                "exactly {tau2(u), shift^2(u)}")

    print("\nSection B -- the three skip generators")
    ok_cls = ok_dist = ok_loops = True
    for u in PERMS:
        y, t = shift(u), shift(shift(u))
        if not (rotclass(u) == rotclass(y) == rotclass(t)):
            ok_cls = False
        if len({u, y, t}) != 3:
            ok_dist = False
        if len({genloop(u), genloop(y), genloop(t)}) != 3:
            ok_loops = False
    check(ok_cls, "u, shift(u), shift^2(u) share one rotation class (720/720)")
    check(ok_dist, "they are pairwise distinct permutations (720/720)")
    check(ok_loops, "they lie on three pairwise distinct marked loops (720/720)")

    print("\nSection C -- the flag bijection")
    flags = {(rotclass(p), genloop(p)) for p in PERMS}
    check(len(flags) == 720, "(class, loop) flags are in bijection with the 720 "
                             "permutations -- an incidence names its generator uniquely")

    print("\nSection D -- the H2'/L2 loop identity")
    ok_d = all(genloop(tau2(x)) == genloop(shift(x)) for x in PERMS)
    check(ok_d, "genLoop(tau2 x) = genLoop(shift x) (720/720)")
    ok_h = all(genloop(tau2(unshift(z))) == genloop(z) for z in PERMS)
    check(ok_h, "h(z) = tau2(unshift z) lies on z's marked loop (720/720)")

    print()
    if FAIL:
        print(f"FAILED {len(FAIL)}:")
        for f in FAIL:
            print("   -", f)
        return 1
    print("all finite steps of s1-proper / pro-L2 / H2-prime verified")
    return 0


if __name__ == "__main__":
    sys.exit(main())
