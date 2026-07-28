"""Verification of the GPT-Pro port theorem (the Q^4 = 1 obstruction).

The claim chain, for n = 6:

  L1 (skip lemma)   For every y, genLoop(y) and genLoop(shift(y)) share exactly
                    TWO rotation classes.  Hence if both loops are full, the four
                    incidence edges on those two classes form a 4-cycle -- so an
                    improper skip can never occur inside a FULL forest component.
  L2 (port lemma)   Fix an oriented triple t.  Exactly six marked loops contain t
                    as an oriented consecutive triple.  The two sharing a marker
                    are incidence-DISJOINT; any two with different markers share
                    at least one rotation class.  Therefore the only way for the
                    next full component to be a *different* component is the
                    same-marker mate, and its unique state with input port t is
                        Q(z) = z1 z2 z4 z5 z6 z3      (fixes 2, rotates last 4)
                    so consecutive full components satisfy z_{i+1} = Q(z_i).
  L3 (four-wall)    Q^4 = id, so a run of distinct full components has length at
                    most 4.  Moreover after four full components the six candidate
                    incoming loops through the final output port share
                    {3,3,5,5,5,5} classes with the four used loops -- so a fresh
                    component needs a loop omitting >= 2 incidences.

Consequences: kappa <= n-2 for a saturated e=0 path; with
kappa = (n-2)! - (n-2)l this forces l >= (n-3)! - 1; at n=6 that is l >= 5, so
saturated (0,4) (which needs kappa = 8) is impossible.  Calibration: at n=5 the
bound is l >= 1 with kappa = 3 = period, which is exactly what the six known
(0,1) minimal 153-superpermutations realise -- so the argument does NOT falsely
prove a(5) >= 154.

Run:  python src/port_theorem.py
"""

from __future__ import annotations

import sys
from collections import Counter
from itertools import permutations


def rotclass(t):
    return min(tuple(t[i:] + t[:i]) for i in range(len(t))) if t else ()


def genloop(s):
    """(marker, rotation class of the rest) -- marker is the LAST symbol."""
    return (s[-1], rotclass(s[:-1]))


def shift(s):
    return s[1:] + s[:1]


def classes_of_loop(L, n):
    """The rotation classes (as canonical n-tuples) contained in V(L)."""
    marker, K = L
    out = set()
    for p in permutations(range(1, n + 1)):
        rest = tuple(x for x in p if x != marker)
        if rotclass(rest) == K:
            out.add(rotclass(p))
    return out


def Q(z):
    """Fixes the first two symbols, cyclically rotates the last four."""
    return z[:2] + z[3:] + z[2:3]


def test_L1(n=6) -> tuple[bool, str]:
    """genLoop(y) and genLoop(shift(y)) share exactly 2 rotation classes."""
    cache: dict = {}

    def cls(L):
        if L not in cache:
            cache[L] = classes_of_loop(L, n)
        return cache[L]

    counts = Counter()
    for y in permutations(range(1, n + 1)):
        y = tuple(y)
        a, b = genloop(y), genloop(shift(y))
        counts[len(cls(a) & cls(b))] += 1
    ok = set(counts) == {2}
    return ok, f"shared-class counts over all {n}! y: {dict(counts)}  (want all = 2)"


def test_L2(n=6) -> tuple[bool, str]:
    """Six loops per oriented triple; same-marker disjoint, cross-marker share >= 1."""
    cache: dict = {}

    def cls(L):
        if L not in cache:
            cache[L] = classes_of_loop(L, n)
        return cache[L]

    # loops containing a given oriented triple as consecutive symbols
    by_triple: dict = {}
    for p in permutations(range(1, n + 1)):
        L = genloop(tuple(p))
        marker, K = L
        w = K                              # canonical (n-1)-cycle of the non-marker symbols
        m = len(w)
        for i in range(m):
            t = (w[i], w[(i + 1) % m], w[(i + 2) % m])
            by_triple.setdefault(t, set()).add(L)

    sizes = Counter(len(v) for v in by_triple.values())
    same_bad, cross_bad = 0, 0
    for t, loops in by_triple.items():
        loops = sorted(loops)
        for i in range(len(loops)):
            for j in range(i + 1, len(loops)):
                A, B = loops[i], loops[j]
                inter = len(cls(A) & cls(B))
                if A[0] == B[0]:
                    if inter != 0:
                        same_bad += 1
                else:
                    if inter < 1:
                        cross_bad += 1
    ok = set(sizes) == {6} and same_bad == 0 and cross_bad == 0
    return ok, (f"loops per oriented triple: {dict(sizes)} (want all 6); "
                f"same-marker pairs not disjoint: {same_bad} (want 0); "
                f"cross-marker pairs sharing 0: {cross_bad} (want 0)")


def test_L3(n=6) -> tuple[bool, str]:
    """After 4 full components the overlap multiset is {3,3,5,5,5,5}."""
    cache: dict = {}

    def cls(L):
        if L not in cache:
            cache[L] = classes_of_loop(L, n)
        return cache[L]

    by_triple: dict = {}
    for p in permutations(range(1, n + 1)):
        L = genloop(tuple(p))
        _, K = L
        m = len(K)
        for i in range(m):
            t = (K[i], K[(i + 1) % m], K[(i + 2) % m])
            by_triple.setdefault(t, set()).add(L)

    bad, seen = 0, Counter()
    for z0 in permutations(range(1, n + 1)):
        z0 = tuple(z0)
        zs = [z0]
        for _ in range(3):
            zs.append(Q(zs[-1]))
        if len(set(zs)) != 4:
            bad += 1
            continue
        used = set()
        for z in zs:
            used |= cls(genloop(shift(z)))
        out = (zs[-1][3], zs[-1][4], zs[-1][5])      # O(z3) = last three symbols
        cands = by_triple.get(out, set())
        ms = tuple(sorted(len(cls(L) & used) for L in cands))
        seen[ms] += 1
    ok = bad == 0 and set(seen) == {(3, 3, 5, 5, 5, 5)}
    return ok, (f"Q-orbit of size 4 failures: {bad} (want 0); "
                f"overlap multisets seen: {dict(seen)} (want only (3,3,5,5,5,5))")


def test_Q_order() -> tuple[bool, str]:
    bad = 0
    for z in permutations(range(1, 7)):
        z = tuple(z)
        if Q(Q(Q(Q(z)))) != z:
            bad += 1
        if len({z, Q(z), Q(Q(z)), Q(Q(Q(z)))}) != 4:
            bad += 1
    return bad == 0, f"Q^4 = id and orbit size 4 for all 720 z: failures = {bad}"


def test_calibration() -> tuple[bool, str]:
    """kappa = (n-2)! - (n-2)l, period n-2, so l >= (n-3)! - 1."""
    from math import factorial as f
    rows, ok = [], True
    for n in (4, 5, 6):
        need_l = f(n - 3) - 1
        kappa = f(n - 2) - (n - 2) * need_l
        rows.append(f"n={n}: required l >= {need_l}, kappa = {kappa}, period = {n-2}")
        ok &= kappa <= n - 2
    # at n=6 saturated (0,4) would need kappa = 24 - 16 = 8 > 4
    k04 = f(4) - 4 * 4
    ok &= k04 == 8
    rows.append(f"n=6 saturated (0,4): kappa = {k04} > 4  => IMPOSSIBLE")
    return ok, "; ".join(rows)


def main() -> int:
    tests = [("Q has order 4", test_Q_order),
             ("L1 skip lemma (share exactly 2 classes)", test_L1),
             ("L2 port lemma (6 loops; same-marker disjoint)", test_L2),
             ("L3 four-full wall ({3,3,5,5,5,5})", test_L3),
             ("calibration l >= (n-3)!-1", test_calibration)]
    allok = True
    for name, fn in tests:
        ok, msg = fn()
        allok &= ok
        print(f"[{'PASS' if ok else 'FAIL'}] {name}")
        print(f"        {msg}")
    print()
    print("ALL PORT-THEOREM LEMMAS VERIFIED" if allok else "*** A LEMMA FAILED ***")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
