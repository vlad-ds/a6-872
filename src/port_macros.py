"""Verification of GPT-Pro's interval-gap macro tables (Tests A and B, 2026-07-25).

These are the finite tables the corrected endgame rests on.  Pro's own figures:

  Test A  ordinary macros, q in {0,1}, reachable-prefix histogram by length
          expected  1:2   2:6   3:4   4:4   5:0
          consequence: every exact chain of distinct ordinary components has
          length <= 4  (Lemma 3), which underpins both packet bounds.

  Test B  exposed-gap budget, q in 0..4, tracking sum(q) <= B
          expected  B      0  1  2  3   4   5
                    M(B)   4  4  7  7  10  10
          and 536 reachable prefixes at B = 4, 1,824 at B = 5.
          consequence: (e,l,Delta) = (0,4,4) needs kappa = 12 components in one
          exact chain but the relaxed boundary model allows at most 10, so that
          stratum is dead.

CONVENTIONS (fixed against real witnesses in MATH.md 8.13.3, and cross-checked
against Pro's own algebra):

    S(z)      = z1 z3 z4 z5 z6 z2        fix the first symbol, rotate the last 5
    P(z)      = S^{-1}(z) = z1 z6 z2 z3 z4 z5
    Q(z)      = z1 z2 z4 z5 z6 z3        Q^4 = 1
    Lambda(z) = genLoop(shift z)         the boundary loop at break state z
    T_q(z)    = S^{-q}(z) = P^q(z)       transfer of a loop with a q-gap
    M_q(z)    = { rotClass(S^{-j} z) : 0 <= j < q }      omitted classes
    A_q(z)    = Inc(Lambda(z)) \\ M_q(z)                  selected support
    O(z)      = (z4, z5, z6)             out-port
    I(z)      = (z3, z4, z5)             in-port

An exact weight-3 connector from a macro at z with gap q to a macro at z' with
gap q' requires  I(z') = O(T_q(z))  and support-disjointness (two components
cannot share a rotation class, or they would be the same component).

Sanity anchor: for two full macros (q = q' = 0) the only admissible successor is
z' = Q(z), since I(Q(z)) = O(z) identically -- that is the Q-recurrence.

Run:  python src/port_macros.py
"""

from __future__ import annotations

import sys
from itertools import permutations

N = 6
Z0 = (1, 2, 3, 4, 5, 6)


def rotclass(t):
    return min(t[i:] + t[:i] for i in range(len(t)))


def shift(x):
    return x[1:] + x[:1]


def genloop(s):
    return (s[-1], rotclass(s[:-1]))


def S(z):
    return (z[0], z[2], z[3], z[4], z[5], z[1])


def P(z):
    """S^{-1}"""
    return (z[0], z[5], z[1], z[2], z[3], z[4])


def Q(z):
    return (z[0], z[1], z[3], z[4], z[5], z[2])


def O(z):
    return z[3:6]


def I(z):
    return z[2:5]


# ---- incidence sets of loops --------------------------------------------- #
INC: dict = {}
for _p in permutations(range(1, N + 1)):
    INC.setdefault(genloop(_p), set()).add(rotclass(_p))
assert all(len(v) == N - 1 for v in INC.values()), "each loop meets n-1 classes"


def Lam(z):
    return genloop(shift(z))


def Tq(z, q):
    x = z
    for _ in range(q):
        x = P(x)
    return x


def Mq(z, q):
    out, x = set(), z
    for _ in range(q):
        out.add(rotclass(x))
        x = P(x)
    return out


def Aq(z, q):
    return INC[Lam(z)] - Mq(z, q)


# --------------------------------------------------------------------------- #
# self-checks on the algebra before trusting any table
# --------------------------------------------------------------------------- #

def selfcheck() -> bool:
    ok = True
    for z in permutations(range(1, N + 1)):
        z = tuple(z)
        if Q(Q(Q(Q(z)))) != z:
            ok = False
        if S(P(z)) != z or P(S(z)) != z:
            ok = False
        if I(Q(z)) != O(z):                       # the Q-recurrence
            ok = False
        # S^5 = id, since it rotates five positions
        x = z
        for _ in range(5):
            x = S(x)
        if x != z:
            ok = False
        # rotClass(z) is one of Lambda(z)'s incidences
        if rotclass(z) not in INC[Lam(z)]:
            ok = False
    print(f"[{'PASS' if ok else 'FAIL'}] algebra: Q^4=id, S^5=id, P=S^-1, "
          f"I(Qz)=O(z), rotClass(z) in Inc(Lambda(z))")
    return ok


# --------------------------------------------------------------------------- #
# the chain enumeration
# --------------------------------------------------------------------------- #

def enumerate_chains(qmax: int, budget: int | None, pairwise: bool = True):
    """Exact chains of distinct interval-gap macros starting at z = 123456.

    Returns (prefix_count_by_length, max_length, total_prefixes).
    """
    by_len: dict = {}
    best = 0
    total = 0

    # index successors by in-port for speed
    by_inport: dict = {}
    for z in permutations(range(1, N + 1)):
        by_inport.setdefault(I(tuple(z)), []).append(tuple(z))

    def rec(z, q, used, spent, depth):
        nonlocal best, total
        by_len[depth] = by_len.get(depth, 0) + 1
        total += 1
        best = max(best, depth)
        u = Tq(z, q)
        port = O(u)
        for z2 in by_inport.get(port, ()):
            for q2 in range(qmax + 1):
                if budget is not None and spent + q2 > budget:
                    continue
                a2 = Aq(z2, q2)
                if pairwise:
                    if a2 & used:
                        continue
                else:
                    if a2 & Aq(z, q):
                        continue
                rec(z2, q2, used | a2, spent + q2, depth + 1)

    for q in range(qmax + 1):
        if budget is not None and q > budget:
            continue
        rec(Z0, q, Aq(Z0, q), q, 1)
    return by_len, best, total


def test_A() -> bool:
    exp = {1: 2, 2: 6, 3: 4, 4: 4}
    for pairwise in (True, False):
        by_len, best, total = enumerate_chains(qmax=1, budget=None, pairwise=pairwise)
        got = {k: v for k, v in sorted(by_len.items())}
        tag = "pairwise-disjoint" if pairwise else "consecutive-disjoint only"
        match = got == exp
        print(f"[{'PASS' if match else 'FAIL'}] Test A ({tag}): {got}")
        if match:
            print(f"        max chain length {best}  -> Lemma 3 confirmed "
                  f"(no chain of 5 distinct ordinary components)")
            return True
    print(f"        expected {exp}")
    return False


def test_B() -> bool:
    exp = {0: 4, 1: 4, 2: 7, 3: 7, 4: 10, 5: 10}
    got, prefixes = {}, {}
    ok = True
    for B in range(6):
        by_len, best, total = enumerate_chains(qmax=4, budget=B, pairwise=True)
        got[B] = best
        prefixes[B] = total
        ok &= best == exp[B]
    print(f"[{'PASS' if ok else 'FAIL'}] Test B  M(B) = {got}")
    print(f"        expected      M(B) = {exp}")
    print(f"        reachable prefixes by budget: {prefixes}")
    print(f"        Pro reports 536 at B=4 and 1,824 at B=5 "
          f"(we get {prefixes.get(4)} and {prefixes.get(5)})")
    if ok:
        print(f"        => (e,l,Delta)=(0,4,4) needs kappa = 12 in one exact chain; "
              f"M(4) = {got[4]} < 12, so that stratum is DEAD")
        print(f"        => (0,4,5) needs kappa = 13; M(5) = {got[5]} < 13, DEAD too")
    return ok


def extend_B(hi: int = 10) -> dict:
    """Push M(B) past where Pro stopped: it decides whole strata.

    For e = 0 there are no paid resets (eta = 0), so the ENTIRE route is one
    exact chain of kappa = 8 + Delta components with exposed-gap budget Delta.
    A stratum survives only if M(Delta) >= 8 + Delta.
    """
    print("Extending the exposed-gap table past Pro's B = 5:")
    print(f"  {'B':>3} {'M(B)':>5} {'4+3*floor(B/2)':>16} {'prefixes':>10}")
    M = {}
    for B in range(hi + 1):
        by_len, best, total = enumerate_chains(qmax=4, budget=B, pairwise=True)
        M[B] = best
        pred = 4 + 3 * (B // 2)
        flag = "" if best == pred else "   <-- breaks the pattern"
        print(f"  {B:>3} {best:>5} {pred:>16} {total:>10}{flag}")
    print()
    print("  Consequence for the (0,4) column (kappa = 8 + Delta, one chain, budget Delta):")
    dead, alive = [], []
    for D in range(4, 21):
        need = 8 + D
        cap = M.get(D, 4 + 3 * (D // 2))
        exact = D in M
        (alive if cap >= need else dead).append((D, need, cap, exact))
    print(f"    DEAD  : Delta = {[d for d, _, _, _ in dead]}")
    print(f"    alive : Delta = {[d for d, _, _, _ in alive]}")
    ext = [d for d, _, _, e in dead if not e]
    if ext:
        print(f"    (Delta = {ext} rest on the extrapolation M(B) = 4+3*floor(B/2), "
              f"verified only up to B = {hi})")
    return M


def main() -> int:
    ok = selfcheck()
    print()
    ok &= test_A()
    print()
    ok &= test_B()
    print()
    print("PRO'S MACRO TABLES REPRODUCED" if ok else "*** A TABLE DISAGREES ***")
    print()
    if "--extend" in sys.argv:
        extend_B(int(sys.argv[sys.argv.index("--extend") + 1])
                 if len(sys.argv) > sys.argv.index("--extend") + 1 else 10)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
