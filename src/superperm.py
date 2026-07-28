"""Core objects for the superpermutation problem.

Everything here is derived from first principles and checked by `test_superperm.py`;
nothing is taken on faith from the literature.  See docs/MATH.md for the writeup.

Conventions
-----------
Symbols are 0..n-1.  A permutation is a tuple of length n.  Permutations are
indexed 0..n!-1 by lexicographic rank (`rank` / `unrank`).

The *overlap* of an ordered pair (s, t) of distinct permutations is the largest
k < n with s[n-k:] == t[:k].  The *weight* of the edge s -> t is n - overlap:
the number of characters appended to a string ending in s to make it end in t.
"""

from __future__ import annotations

from functools import lru_cache
from itertools import permutations as _iperms


class SuperpermGraph:
    """The weighted digraph on the n! permutations of {0,...,n-1}."""

    def __init__(self, n: int):
        self.n = n
        self.perms: list[tuple[int, ...]] = sorted(_iperms(range(n)))
        self.N = len(self.perms)
        self._index = {p: i for i, p in enumerate(self.perms)}
        # succ[w] is a list, indexed by permutation id, of the ids reachable at
        # weight exactly w.  Weight ranges over 1..n.
        self.succ: list[list[list[int]]] = [None] * (n + 1)  # type: ignore[list-item]
        self._build()

    # -- indexing ---------------------------------------------------------

    def index(self, perm) -> int:
        return self._index[tuple(perm)]

    def perm(self, i: int) -> tuple[int, ...]:
        return self.perms[i]

    # -- graph construction ----------------------------------------------

    def _build(self) -> None:
        n = self.n
        for w in range(1, n + 1):
            self.succ[w] = [[] for _ in range(self.N)]
        for i, s in enumerate(self.perms):
            for j, t in enumerate(self.perms):
                if i == j:
                    continue
                self.succ[self.weight_of(s, t)][i].append(j)

    def weight_of(self, s, t) -> int:
        """n - (largest k < n with s[n-k:] == t[:k])."""
        n = self.n
        for k in range(n - 1, 0, -1):
            if s[n - k:] == t[:k]:
                return n - k
        return n

    def weight(self, i: int, j: int) -> int:
        return self.weight_of(self.perms[i], self.perms[j])

    # -- the weight-1 structure (1-cycles) --------------------------------

    def shift(self, i: int) -> int:
        """The unique weight-1 successor: cyclic left rotation."""
        p = self.perms[i]
        return self._index[p[1:] + p[:1]]

    def one_cycles(self) -> list[list[int]]:
        """Orbits of `shift`.  Each has size n; there are (n-1)! of them.

        Returned in a canonical order: sorted by their smallest member, and each
        cycle listed starting from its smallest member.
        """
        seen = [False] * self.N
        cycles = []
        for i in range(self.N):
            if seen[i]:
                continue
            cyc, j = [], i
            while not seen[j]:
                seen[j] = True
                cyc.append(j)
                j = self.shift(j)
            cycles.append(cyc)
        return cycles

    # -- string <-> path --------------------------------------------------

    def path_length(self, path: list[int]) -> int:
        """Length of the shortest string realising `path` in order."""
        return self.n + sum(self.weight(path[k], path[k + 1]) for k in range(len(path) - 1))

    def path_to_string(self, path: list[int]) -> str:
        n = self.n
        out = list(self.perms[path[0]])
        for k in range(len(path) - 1):
            w = self.weight(path[k], path[k + 1])
            out.extend(self.perms[path[k + 1]][n - w:])
        return "".join(str(c + 1) for c in out)


# ---------------------------------------------------------------------------
# Verification: these functions take a raw string and answer, from scratch,
# whether it is a superpermutation.  They deliberately share no code with the
# search, so a bug in the search cannot make a bad witness look good.
# ---------------------------------------------------------------------------


def is_superpermutation(s: str, n: int) -> tuple[bool, dict]:
    """Scan `s` for every permutation of the first n symbols.

    Symbols are the characters '1'..'n' (Egan/OEIS convention).  Returns
    (ok, info) where info records length, how many of the n! permutations were
    found, and the first missing one.
    """
    alphabet = {chr(ord("1") + k) for k in range(n)}
    bad = sorted(set(s) - alphabet)
    found = set()
    for i in range(len(s) - n + 1):
        w = s[i:i + n]
        if len(set(w)) == n and set(w) <= alphabet:
            found.add(w)
    target = {"".join(p) for p in _iperms(sorted(alphabet))}
    missing = sorted(target - found)
    info = {
        "length": len(s),
        "n": n,
        "found": len(found),
        "needed": len(target),
        "missing_count": len(missing),
        "first_missing": missing[0] if missing else None,
        "foreign_symbols": bad,
        "waste": len(s) - (n + len(target) - 1),
    }
    return (not bad and not missing), info


def string_to_path(s: str, n: int) -> list[str]:
    """The ordered sequence of permutation-substrings occurring in `s`."""
    alphabet = {chr(ord("1") + k) for k in range(n)}
    out = []
    for i in range(len(s) - n + 1):
        w = s[i:i + n]
        if len(set(w)) == n and set(w) <= alphabet:
            out.append(w)
    return out


@lru_cache(maxsize=None)
def graph(n: int) -> SuperpermGraph:
    return SuperpermGraph(n)


# ---------------------------------------------------------------------------
# Bookkeeping identities used throughout the campaign.
# ---------------------------------------------------------------------------


def waste_of_length(length: int, n: int) -> int:
    """Characters spent beyond the theoretical floor of n + n! - 1."""
    fact = 1
    for k in range(2, n + 1):
        fact *= k
    return length - (n + fact - 1)


def length_of_waste(waste: int, n: int) -> int:
    fact = 1
    for k in range(2, n + 1):
        fact *= k
    return waste + n + fact - 1


def houston_lower_bound(n: int) -> int:
    """n! + (n-1)! + (n-2)! + n - 3 -- the 4chan/Houston lower bound.

    Reproduces the exact minimum for n = 3, 4 but is one short at n = 5
    (gives 152, true value 153).  At n = 6 it gives 867, which is the current
    best published lower bound.  Equivalently: W(6, w) < 720 for all w <= 141.
    """
    f = [1]
    for k in range(1, n + 1):
        f.append(f[-1] * k)
    return f[n] + f[n - 1] + f[n - 2] + n - 3


def palindromic_construction_length(n: int) -> int:
    """1! + 2! + ... + n! -- the classical recursive construction.

    This was believed optimal until Houston's n = 6 counterexample of length
    872 (this formula gives 873).
    """
    f, s = 1, 0
    for k in range(1, n + 1):
        f *= k
        s += f
    return s


def egan_formula(n: int) -> int:
    """n! + (n-1)! + (n-2)! + (n-3)! + n - 3.

    UNVERIFIED LABEL: this expression appears in the literature around Egan's
    2018 work but the present code has not confirmed whether it is stated as an
    upper bound (a construction) or a lower bound, nor its range of validity.
    At n = 7 it gives 5908 while the published best upper bound is 5906, so it
    is *not* the n = 7 record construction.  Kept only for bookkeeping; nothing
    in this campaign depends on it.  See docs/MATH.md, open question OQ-1.
    """
    f = [1]
    for k in range(1, n + 1):
        f.append(f[-1] * k)
    return f[n] + f[n - 1] + f[n - 2] + f[n - 3] + n - 3


if __name__ == "__main__":
    print(f"{'n':>3} {'houston_lb':>11} {'sum k!':>8} {'egan_formula':>13}")
    for n in range(3, 9):
        print(f"{n:>3} {houston_lower_bound(n):>11} "
              f"{palindromic_construction_length(n):>8} {egan_formula(n):>13}")
