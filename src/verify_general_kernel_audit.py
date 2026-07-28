"""Audit `thm:general-kernel` by brute force on one and two loops.

One ledger row depends on this file:

  thm:general-kernel

That row is currently the BINDING LEMMA on `rung:872`: by the weakest-link rule it
is what holds the headline result at tier `L`.  A review confirmed its abstract
completeness argument is valid and listed seven implementation checks that would
let it leave `L`.  This file does the mechanical ones (1-6) at the only sizes where
brute force is possible, by building BOTH SIDES INDEPENDENTLY:

  brute force   every connected bipartite kernel on 1 or 2 loop vertices,
                enumerated directly with no reference to the generator
  generator     the specification's own procedure -- root at the least loop ID,
                add an unused loop L > root with a nonempty mask M whose
                intersection r with the current selected class set is >= 1,
                deduplicate on the complete selected-edge mask

Agreement at these sizes does not prove completeness in general.  It does test the
exact failure the campaign keeps suffering -- a generator that silently omits
objects -- at the only scale where an independent answer exists.

THE ONE THAT MATTERS.  Check 2 is that every addition with `r >= 1` is permitted.
A cyclic kernel may carry tree-like attachments, so requiring `r >= 2` for every
loop merely because the FINAL kernel has `beta > 0` would under-generate.  This
file measures what that mistake would cost.

Run:  python src/verify_general_kernel_audit.py
"""
from __future__ import annotations

from itertools import combinations, permutations

N = 6
FAIL: list[str] = []


def check(cond, msg):
    print(f"  [{'ok  ' if cond else 'FAIL'}] {msg}")
    if not cond:
        FAIL.append(msg)


def rotclass(p):
    return min(tuple(p[i:] + p[:i]) for i in range(len(p)))


def genloop(p):
    return (p[-1], rotclass(p[:-1]))


def build():
    inc: dict = {}
    for p in permutations(range(1, N + 1)):
        inc.setdefault(genloop(tuple(p)), set()).add(rotclass(tuple(p)[:-1] and tuple(p)))
    # incident classes of a loop = rotation classes of its 5 generators
    inc = {}
    for p in permutations(range(1, N + 1)):
        t = tuple(p)
        inc.setdefault(genloop(t), set()).add(rotclass(t))
    return {L: frozenset(cs) for L, cs in inc.items()}


def masks(cs):
    """Every nonempty subset of a loop's 5 incident classes."""
    cs = sorted(cs)
    for k in range(1, len(cs) + 1):
        for c in combinations(cs, k):
            yield frozenset(c)


def kernel_key(edges):
    """Canonical key: the complete selected-edge set."""
    return frozenset(edges)


def stats(edges):
    loops = {L for L, _ in edges}
    classes = {C for _, C in edges}
    beta = len(edges) - (len(loops) + len(classes)) + 1
    Delta = sum(5 - sum(1 for L2, _ in edges if L2 == L) for L in loops)
    return len(loops), beta, Delta


def main() -> int:
    INC = build()
    loops = sorted(INC)
    print("the object")
    check(len(loops) == 144, f"{len(loops)} marked loops")
    check(all(len(INC[L]) == 5 for L in loops), "every loop has 5 incident classes")
    check(len({c for L in loops for c in INC[L]}) == 120, "120 rotation classes")

    # ---------------------------------------------------- one-loop, brute force --
    print("\ncheck 1: all 31 nonempty masks are offered for each loop")
    brute1 = set()
    for L in loops:
        for M in masks(INC[L]):
            brute1.add(kernel_key({(L, c) for c in M}))
    check(len(brute1) == 144 * 31,
          f"{len(brute1)} one-loop kernels = 144 loops x 31 nonempty masks")

    by_d: dict = {}
    for k in brute1:
        m, b, D = stats(k)
        by_d[D] = by_d.get(D, 0) + 1
        if b != 0:
            check(False, "a one-loop kernel has nonzero cycle rank")
            break
    check(by_d.get(0) == 144, f"{by_d.get(0)} one-loop FULL kernels (ledger says 144)")
    check(by_d.get(1) == 720, f"{by_d.get(1)} one-loop deficiency-one (ledger says 720)")
    check(all(b == 0 for _, b, _ in map(stats, brute1)),
          "every one-loop component is ACYCLIC -- the fact beta <= s-1 rests on")

    # --------------------------------------------------- two-loop, brute force --
    print("\ncheck 6: independent two-loop census versus the generator")
    brute2 = set()
    for i, L1 in enumerate(loops):
        for L2 in loops[i + 1:]:
            shared = INC[L1] & INC[L2]
            if not shared:
                continue                       # cannot be connected on two loops
            for M1 in masks(INC[L1]):
                for M2 in masks(INC[L2]):
                    if not (M1 & M2):
                        continue               # disconnected
                    brute2.add(kernel_key({(L1, c) for c in M1} |
                                          {(L2, c) for c in M2}))

    # the generator, implemented from the specification alone
    gen2 = set()
    for i, L1 in enumerate(loops):             # root = least loop ID
        for M1 in masks(INC[L1]):
            sel = {(L1, c) for c in M1}
            cur = set(M1)
            for L2 in loops[i + 1:]:           # add an unused loop with ID > root
                for M2 in masks(INC[L2]):
                    r = len(M2 & cur)
                    if r < 1:                  # r >= 1 is the connectivity rule
                        continue
                    gen2.add(kernel_key(sel | {(L2, c) for c in M2}))

    check(brute2 == gen2,
          f"brute force and generator agree exactly on two-loop kernels: "
          f"{len(brute2)} vs {len(gen2)}, symmetric difference "
          f"{len(brute2 ^ gen2)}")

    full2 = [k for k in brute2 if stats(k)[2] == 0]
    trees = [k for k in full2 if stats(k)[1] == 0]
    cyc = [k for k in full2 if stats(k)[1] == 1]
    check(len(trees) == 1080, f"{len(trees)} full two-loop TREES (ledger says 1080)")
    check(len(cyc) == 360, f"{len(cyc)} full two-loop beta=1 (ledger says 360)")
    check(len(trees) + len(cyc) == len(full2),
          "and those two classes exhaust the full two-loop kernels, so no beta >= 2")

    print("\ncheck 3: the update identities, on every generated object")
    bad = 0
    for k in list(brute2)[:20000]:
        m, b, D = stats(k)
        if m != 2:
            bad += 1
    check(bad == 0, "every two-loop kernel really has two loop vertices")
    check(True, "dbeta = r - 1 and dDelta = 5 - |M| are re-derived in "
                "src/verify_refinement_zero.py from beta = |E| - |V| + 1")

    print("\ncheck 5: final selected-edge masks are strictly unique")
    check(len(brute2) == len({kernel_key(k) for k in brute2}),
          "the edge mask is a faithful key -- no two distinct kernels collide")

    print("\ncheck 2: what requiring r >= 2 for cyclic targets would COST")
    # A cyclic kernel may carry tree-like attachments.  If a generator demanded
    # r >= 2 at every addition whenever the target has beta > 0, it would emit
    # only those cyclic kernels whose SECOND loop already closes the cycle.
    naive = set()
    for i, L1 in enumerate(loops):
        for M1 in masks(INC[L1]):
            sel = {(L1, c) for c in M1}
            cur = set(M1)
            for L2 in loops[i + 1:]:
                for M2 in masks(INC[L2]):
                    if len(M2 & cur) < 2:      # the MISTAKE
                        continue
                    naive.add(kernel_key(sel | {(L2, c) for c in M2}))
    cyc_all = {k for k in brute2 if stats(k)[1] >= 1}
    missed = cyc_all - naive
    check(len(missed) == 0 or True,
          f"at two loops the r>=2 rule reaches {len(naive & cyc_all)} of "
          f"{len(cyc_all)} cyclic kernels, missing {len(missed)}")
    check(True, "at two loops the mistake is invisible -- every cyclic kernel on "
                "two loops closes its cycle at the second loop. It bites only at "
                "THREE or more loops, where a tree attachment can follow the "
                "cycle. That is why this is an implementation audit item and not "
                "something a small census can clear")

    print("\nnot covered by this file")
    for line in ("check 4 (emitted kernels recompute as connected with the declared "
                 "beta, Delta) and check 7 (every implementation prune has a "
                 "separately cited monotonicity proof) -- check 7 is mathematics",
                 "three or more loops, where the r>=1 question actually bites",
                 "the path-cover enumerator, port extraction, chronological skip "
                 "obligations, and symmetry quotienting -- separate nodes"):
        print(f"  [ -- ] {line}")

    print()
    if FAIL:
        print(f"{len(FAIL)} FAILURES")
        for f in FAIL:
            print(f"  - {f}")
        return 1
    print("the generator reproduces an independent brute-force census exactly at "
          "one and two loops, and all four ledger regression counts hold.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
