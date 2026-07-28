"""Reference implementation of the Chaffin method.

W(n, w) := the largest number of *distinct* permutations of n symbols that can
occur as substrings of a single string with waste w, where the waste of a
string of length L containing p distinct permutations is

    waste = L - (n + p - 1).

Then the minimal superpermutation length is

    a(n) = (n + n! - 1) + min { w : W(n, w) = n! }.

For n = 6 that reads a(6) = 725 + min{ w : W(6, w) = 720 }; the known upper
bound 872 says W(6, 147) = 720, and "is 871 possible?" is exactly the question
"is W(6, 146) = 720?".

Two reductions make the search tractable, both proved in docs/MATH.md:

  R1 (simple paths suffice).  The edge weight n - overlap satisfies the triangle
     inequality, so a walk that revisits a permutation can be short-cut to a
     simple path of no greater cost visiting the same set.  Short-cutting can
     only add permutations, never remove them.  So the maximum in W(n, w) is
     attained by a simple path.

  R2 (canonical start).  Relabelling symbols is an automorphism of the weighted
     digraph, and acts simply transitively on permutations, so we may assume the
     string's first permutation is the identity 12...n.  Factor of n!.

and the search is pruned by the Chaffin bound:

  P1.  If the path so far visits `count` permutations and `r` waste remains,
       the remainder of the string -- read as a string starting at the current
       permutation -- has waste at most r, hence contains at most W(n, r)
       permutations, one of which is the current one.  So the final total is at
       most count + W(n, r) - 1.  This needs W(n, r) for r < w only, so the
       table is built upwards.

This module is the readable reference: it is slow but is the thing the fast C
implementation is checked against.
"""

from __future__ import annotations

import sys
from math import factorial

from superperm import SuperpermGraph, length_of_waste


class ChaffinSolver:
    def __init__(self, n: int):
        self.n = n
        self.g = SuperpermGraph(n)
        self.N = self.g.N
        # moves[i] = list of (cost, j): cost = weight - 1 waste units.
        # Sorted by cost so the DFS tries cheap continuations first, which finds
        # good incumbents early and makes the P1 prune bite sooner.
        self.moves: list[list[tuple[int, int]]] = []
        for i in range(self.N):
            row = []
            for w in range(1, n + 1):
                for j in self.g.succ[w][i]:
                    row.append((w - 1, j))
            row.sort()
            self.moves.append(row)
        self.table: list[int] = []          # table[w] = W(n, w)
        self.witness: list[list[int]] = []  # witness[w] = a path attaining it
        self.nodes_visited = 0

    # -- the search ------------------------------------------------------

    def solve(self, max_waste: int, verbose: bool = False):
        """Fill table[0..max_waste].  Returns the table."""
        start = self.g.index(tuple(range(self.n)))
        for w in range(len(self.table), max_waste + 1):
            self.best = 0
            self.best_path: list[int] = []
            self.budget = w
            self.nodes_visited = 0
            visited = [False] * self.N
            visited[start] = True
            self._dfs(start, visited, [start], 0, 1)
            self.table.append(self.best)
            self.witness.append(list(self.best_path))
            if verbose:
                print(f"  W({self.n},{w}) = {self.best}"
                      f"   (nodes {self.nodes_visited})", flush=True)
            if self.best == factorial(self.n):
                break
        return self.table

    def _dfs(self, node, visited, path, waste, count):
        self.nodes_visited += 1
        if count > self.best:
            self.best = count
            self.best_path = list(path)
        remaining = self.budget - waste
        # P1: nothing further can beat the incumbent.
        if count + self._cap(remaining) - 1 <= self.best:
            return
        for cost, nxt in self.moves[node]:
            if cost > remaining:
                break  # moves are cost-sorted
            if visited[nxt]:
                continue
            if count + self._cap(remaining - cost) <= self.best:
                # even a perfect continuation from `nxt` cannot beat the incumbent
                continue
            visited[nxt] = True
            path.append(nxt)
            self._dfs(nxt, visited, path, waste + cost, count + 1)
            path.pop()
            visited[nxt] = False

    def _cap(self, r: int) -> int:
        """Upper bound on permutations reachable in a string of waste <= r."""
        if r < len(self.table):
            return self.table[r]
        # Not yet computed: fall back on the trivial cap.  (Only happens if the
        # table is being used out of order, which solve() never does.)
        return factorial(self.n)


def chaffin_table(n: int, max_waste: int, verbose: bool = False) -> list[int]:
    s = ChaffinSolver(n)
    return s.solve(max_waste, verbose=verbose)


def chaffin_min_length(n: int, max_waste: int | None = None) -> int:
    """The minimal superpermutation length for n, by exhaustive Chaffin search."""
    if max_waste is None:
        max_waste = 4 * factorial(n)  # generous; solve() stops at n!
    s = ChaffinSolver(n)
    t = s.solve(max_waste)
    for w, v in enumerate(t):
        if v == factorial(n):
            return length_of_waste(w, n)
    raise RuntimeError(f"n={n}: no full cover within waste {max_waste}")


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    mw = int(sys.argv[2]) if len(sys.argv) > 2 else 4 * factorial(n)
    print(f"Chaffin table for n={n}, max waste {mw}")
    s = ChaffinSolver(n)
    t = s.solve(mw, verbose=True)
    full = factorial(n)
    for w, v in enumerate(t):
        flag = "  <-- all permutations" if v == full else ""
        print(f"W({n},{w:3d}) = {v:4d}   length {length_of_waste(w, n):5d}{flag}")
