#!/usr/bin/env python3
"""Slow, independent Python cross-check of the exact-chain enumerator.

It reconstructs the interface system from permutations rather than reading any
C++ tables. Defaults reproduce the published n=6 values through budget 5 and
the new n=7 values through budget 10.
"""

from __future__ import annotations
from proof_checks import require

import argparse
import itertools
import math
import sys
import time
from dataclasses import dataclass
from typing import Iterable

sys.setrecursionlimit(10000)


def rotations(p: tuple[int, ...]) -> Iterable[tuple[int, ...]]:
    for k in range(len(p)):
        yield p[k:] + p[:k]


def rotation_key(p: tuple[int, ...]) -> tuple[int, ...]:
    return min(rotations(p))


def P_map(z: tuple[int, ...]) -> tuple[int, ...]:
    return (z[0], z[-1], *z[1:-1])


def P_power(z: tuple[int, ...], g: int) -> tuple[int, ...]:
    for _ in range(g):
        z = P_map(z)
    return z


@dataclass
class System:
    n: int
    permutations: list[tuple[int, ...]]
    support: list[list[int]]
    successors: list[list[tuple[int, ...]]]

    @classmethod
    def build(cls, n: int) -> "System":
        perms = list(itertools.permutations(range(n)))
        pidx = {p: i for i, p in enumerate(perms)}
        class_keys = sorted({rotation_key(p) for p in perms})
        cidx = {key: i for i, key in enumerate(class_keys)}
        require(len(perms) == math.factorial(n), 'verification failed: crosscheck_macro_chain.py:54')
        require(len(class_keys) == math.factorial(n - 1), 'verification failed: crosscheck_macro_chain.py:55')

        support: list[list[int]] = []
        successors: list[list[tuple[int, ...]]] = []
        for z in perms:
            shifted = z[1:] + z[:1]
            marker = shifted[-1]
            prefix = shifted[:-1]
            incident = {
                cidx[rotation_key(prefix[k:] + prefix[:k] + (marker,))]
                for k in range(n - 1)
            }
            require(len(incident) == n - 1, 'verification failed: crosscheck_macro_chain.py:67')

            z_support: list[int] = []
            z_successors: list[tuple[int, ...]] = []
            for g in range(n - 1):
                omitted = {
                    cidx[rotation_key(P_power(z, i))]
                    for i in range(g)
                }
                require(omitted <= incident, 'verification failed: crosscheck_macro_chain.py:76')
                selected = incident - omitted
                require(len(selected) == n - 1 - g, 'verification failed: crosscheck_macro_chain.py:78')
                mask = 0
                for c in selected:
                    mask |= 1 << c
                z_support.append(mask)

                transferred = P_power(z, g)
                fixed = transferred[3:]
                remaining = tuple(a for a in range(n) if a not in fixed)
                require(len(remaining) == 3, 'verification failed: crosscheck_macro_chain.py:87')
                next_ids = []
                for r in itertools.permutations(remaining):
                    nxt = (r[0], r[1], *fixed, r[2])
                    next_ids.append(pidx[nxt])
                require(len(next_ids) == 6 and len(set(next_ids)) == 6, 'verification failed: crosscheck_macro_chain.py:92')
                z_successors.append(tuple(next_ids))

            support.append(z_support)
            successors.append(z_successors)

        return cls(n=n, permutations=perms, support=support, successors=successors)


def exact_M(system: System, budget: int) -> tuple[int, int, tuple[int, ...]]:
    nodes = 0
    best = 0
    gaps: list[int] = []
    best_gaps: tuple[int, ...] = ()

    def dfs(z: int, used: int, spent: int, length: int) -> None:
        nonlocal nodes, best, best_gaps
        nodes += 1
        if length > best:
            best = length
            best_gaps = tuple(gaps)
        for g in range(system.n - 1):
            if spent + g > budget:
                break
            selected = system.support[z][g]
            if selected & used:
                continue
            gaps.append(g)
            new_used = used | selected
            for nxt in system.successors[z][g]:
                dfs(nxt, new_used, spent + g, length + 1)
            gaps.pop()

    # Every break state is relabelling-equivalent to the lexicographically first
    # permutation, so this normalized root loses no chain.
    dfs(0, 0, 0, 0)
    return best, nodes, best_gaps


def run(n: int, hi: int) -> None:
    started = time.perf_counter()
    system = System.build(n)
    print(
        f"n={n}: {len(system.permutations)} permutations, "
        f"{math.factorial(n-1)} rotation classes"
    )
    expected = {
        6: (4, 4, 7, 7, 10, 10),
        7: (5, 5, 9, 9, 13, 13, 16, 16, 20, 20, 24),
    }
    values = []
    for g in range(hi + 1):
        t0 = time.perf_counter()
        m, nodes, gaps = exact_M(system, g)
        values.append(m)
        print(
            f"G={g} M={m} nodes={nodes} sec={time.perf_counter()-t0:.3f} "
            f"gaps={','.join(map(str, gaps))}"
        )
    if n in expected and hi < len(expected[n]):
        require(tuple(values) == expected[n][: hi + 1], 'verification failed: crosscheck_macro_chain.py:152')
    print(f"cross-check passed in {time.perf_counter()-started:.3f}s")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, choices=(6, 7), default=7)
    parser.add_argument("--max-budget", type=int, default=None)
    args = parser.parse_args()
    hi = args.max_budget if args.max_budget is not None else (5 if args.n == 6 else 10)
    run(args.n, hi)


if __name__ == "__main__":
    main()
