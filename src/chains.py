"""The 1-cycle chain structure, and the finite check that would push 867 -> 868.

Background is docs/MATH.md section 8.  In brief, for a superpermutation whose
path traverses every 1-cycle as a single full run (R = 120 runs):

  * consecutive full 1-cycles joined by a cost-1 separator follow the map
        h(x) = tau2(shift^{-1}(x)),   tau2(a1..a6) = a3 a4 a5 a6 a2 a1
    whose orbits have size 5 -- so at most 5 full 1-cycles chain together;
  * hence at least ceil(120/5) = 24 chains, at least 23 separators of cost >= 2,
    and waste >= 96 + 46 = 142, i.e. a(6) >= 867.  This *is* the published bound.

Achieving waste = 142 exactly therefore forces a very rigid configuration:

  C1  the 120 1-cycles are exactly covered by 24 pairwise disjoint h-orbits;
  C2  the 24 chains link into one path via 23 separators of weight exactly 3,
      each running from a chain's last permutation to the next chain's first.

C1 is satisfiable (`exact_cover_exists`).  C2 is the open one, and it is a
small search: 24 levels, branching at most 6.  If C2 is unsatisfiable then
waste >= 143 and a(6) >= 868.

Run:  python src/chains.py
"""

from __future__ import annotations

import sys
from itertools import permutations

from superperm import SuperpermGraph

N = 6


def build(N=N):
    g = SuperpermGraph(N)
    cycles = g.one_cycles()
    cid = {}
    for k, c in enumerate(cycles):
        for x in c:
            cid[x] = k

    def tau2(i):
        p = g.perm(i)
        return g.index(p[2:] + (p[1], p[0]))

    def inv_shift(i):
        p = g.perm(i)
        return g.index(p[-1:] + p[:-1])

    h = lambda x: tau2(inv_shift(x))
    return g, cycles, cid, h, inv_shift


def orbits_of(h, size):
    seen = [False] * size
    out = []
    for i in range(size):
        if seen[i]:
            continue
        o, j = [], i
        while not seen[j]:
            seen[j] = True
            o.append(j)
            j = h(j)
        out.append(o)
    return out


def exact_cover_exists(sets_u, n_elems, k):
    """Can `k` pairwise disjoint sets from `sets_u` cover all n_elems elements?"""
    maskof = [sum(1 << c for c in s) for s in sets_u]
    cover = {c: [] for c in range(n_elems)}
    for si, s in enumerate(sets_u):
        for c in s:
            cover[c].append(si)

    def rec(used, depth):
        if depth == k:
            return used == (1 << n_elems) - 1
        pick, opts = None, None
        for c in range(n_elems):
            if used >> c & 1:
                continue
            o = [si for si in cover[c] if not (used & maskof[si])]
            if opts is None or len(o) < len(opts):
                pick, opts = c, o
                if not o:
                    return False
        for si in opts:
            if rec(used | maskof[si], depth + 1):
                return True
        return False

    return rec(0, 0)


def check_C2(N=N, verbose=True):
    """Search for 24 chains covering all 120 1-cycles, linked by weight-3 edges.

    A *chain instance* is determined by its starting permutation x: it traverses
    the 1-cycles of x, h(x), h^2(x), h^3(x), h^4(x) in full, starting the string
    at x and ending at shift^{-1}(h^4(x)).  There are 720 chain instances
    (144 orbits x 5 rotations).

    By R2 the string's first permutation is the identity, so chain 1 starts at
    the identity.  Returns (found, witness_chain_starts, nodes_explored).
    """
    g, cycles, cid, h, inv_shift = build(N)
    NC = len(cycles)
    CHAIN = N - 1          # h-orbit size: max full 1-cycles per chain
    NCHAIN = NC // CHAIN   # number of chains needed

    # chain instance keyed by start permutation
    chain_cycles = {}   # start -> frozenset of 5 one-cycle ids
    chain_end = {}      # start -> last permutation of the chain
    for x in range(g.N):
        seq = [x]
        for _ in range(CHAIN - 1):
            seq.append(h(seq[-1]))
        cs = frozenset(cid[y] for y in seq)
        if len(cs) != CHAIN:
            continue        # orbit shorter than expected; not a full chain
        chain_cycles[x] = cs
        chain_end[x] = inv_shift(seq[-1])

    # weight-3 successors of each permutation (6 of them)
    w3 = {i: list(g.succ[3][i]) for i in range(g.N)}

    start = g.index(tuple(range(N)))
    nodes = 0
    used_mask = 0
    witness = []

    def rec(cur_start, used, depth):
        nonlocal nodes
        nodes += 1
        used |= sum(1 << c for c in chain_cycles[cur_start])
        witness.append(cur_start)
        if depth == NCHAIN:
            ok = used == (1 << NC) - 1
            if ok:
                return True
            witness.pop()
            return False
        # link to the next chain: weight-3 edge from this chain's end to the
        # next chain's start permutation
        for nxt in w3[chain_end[cur_start]]:
            if nxt not in chain_cycles:
                continue
            cs = chain_cycles[nxt]
            if any(used >> c & 1 for c in cs):
                continue
            if rec(nxt, used, depth + 1):
                return True
        witness.pop()
        return False

    found = rec(start, used_mask, 1)
    return found, list(witness), nodes


def main():
    g, cycles, cid, h, inv_shift = build()
    orbs = orbits_of(h, g.N)
    sets = [frozenset(cid[x] for x in o) for o in orbs]

    print(f"1-cycles                     : {len(cycles)}")
    print(f"h-orbits                     : {len(orbs)}  (all size 5: {all(len(o) == 5 for o in orbs)})")
    print(f"distinct 1-cycle 5-sets      : {len(set(sets))}")
    occ = {}
    for s in set(sets):
        for c in s:
            occ[c] = occ.get(c, 0) + 1
    print(f"orbits per 1-cycle           : {sorted(set(occ.values()))}")
    print(f"partitions the 1-cycles?     : "
          f"{len(set(sets)) == 24 and set(occ.values()) == {1}}")

    print()
    print("C1  exact cover of 120 1-cycles by 24 disjoint h-orbits ... ", end="", flush=True)
    print("EXISTS" if exact_cover_exists(sorted(set(sets), key=sorted), 120, 24)
          else "DOES NOT EXIST")

    print("C2  24 chains linked into a path by weight-3 edges ....... ", end="", flush=True)
    found, wit, nodes = check_C2()
    print(("SATISFIABLE" if found else "UNSATISFIABLE") + f"   ({nodes} nodes)")
    if found:
        print("    chain start permutations:",
              [ "".join(str(c + 1) for c in g.perm(x)) for x in wit[:6] ], "...")
        print("    => this relaxation does NOT rule out waste 142; 867 stands.")
    else:
        print("    => waste >= 143, i.e. a(6) >= 868.")
        print("       No longer conditional on R = 120: the defect-0 analysis FORCES")
        print("       every 1-cycle to be traversed fully exactly once and every block")
        print("       to be contiguous, so C2 is the complete case.")
        print("       Full argument: docs/PROOF_868.md")


if __name__ == "__main__":
    main()


# --- generalised chain search (MATH.md 8.8) ----------------------------------

def check_chains(N=6, nchains=None, link_weight=3, verbose=False):
    """Chains of VARIABLE length along h-orbits, linked by weight-`link_weight` edges.

    A chain is a contiguous h-run inside one orbit: starting at entry e it covers
    the 1-cycles of e, h(e), ..., h^(t-1)(e), each traversed in full, joined by
    h-edges.  Chains must lie in DISTINCT orbits (two chains in one orbit would
    share a genLoop and so not raise v), must cover every 1-cycle exactly once,
    and are joined by edges of weight `link_weight` from a chain's last
    permutation to the next chain's first.

    nchains = NC // (N-1)      reproduces C2 (the l = 0 case, all chains full)
    nchains = NC // (N-1) + 1  is the l = 1, R = NC case of MATH.md 8.8

    Returns (found, witness_chain_starts_and_lengths, nodes).
    """
    g, cycles, cid, h, inv_shift = build(N)
    NC = len(cycles)
    maxlen = N - 1
    if nchains is None:
        nchains = NC // maxlen

    orbit_of = {}
    orbits = orbits_of(h, g.N)
    for oi, o in enumerate(orbits):
        for e in o:
            orbit_of[e] = oi

    w_link = {i: list(g.succ[link_weight][i]) for i in range(g.N)}

    nodes = 0
    witness = []

    def chain_from(e, t):
        """(cycle ids covered, last permutation) for a t-long chain starting at e."""
        cur, cyc_ids = e, []
        for _ in range(t):
            cyc_ids.append(cid[cur])
            cur = h(cur)
        # cur is now the entry AFTER the chain; the chain's last full traversal
        # started at h^(t-1)(e), so it ends at inv_shift of that entry
        last_entry = e
        for _ in range(t - 1):
            last_entry = h(last_entry)
        return cyc_ids, inv_shift(last_entry)

    def rec(start, used_cycles, used_orbits, depth, remaining):
        nonlocal nodes
        nodes += 1
        oi = orbit_of[start]
        if oi in used_orbits:
            return False
        # a chain may be 1..maxlen long, but must leave enough for the rest
        lo = max(1, remaining - (nchains - depth) * maxlen)
        for t in range(max(1, lo), maxlen + 1):
            if t > remaining:
                break
            cyc_ids, last = chain_from(start, t)
            if len(set(cyc_ids)) != t or any(c in used_cycles for c in cyc_ids):
                continue
            nu = used_cycles | set(cyc_ids)
            witness.append((start, t))
            if depth == nchains:
                if remaining - t == 0 and len(nu) == NC:
                    return True
            else:
                for nxt in w_link[last]:
                    if rec(nxt, nu, used_orbits | {oi}, depth + 1, remaining - t):
                        return True
            witness.pop()
        return False

    start0 = g.index(tuple(range(N)))
    found = rec(start0, set(), set(), 1, NC)
    return found, list(witness), nodes


def check_full_arcs(N=6, delta=0, max_link=None):
    """All-arcs-full case: is excess <= delta achievable?  (MATH.md 8.8)

    Every 1-cycle is traversed in full, so the walk is a sequence of full 1-cycle
    traversals.  Consecutive ones are joined either by the h-edge (staying in the
    current orbit, weight 2, defect 0) or by a link of weight w >= 3 starting a new
    block-visit, with

        defect(link) = w - 2 - dv,      dv = 1 iff the target orbit is FRESH,

    so w=3 fresh costs 0, w=3 revisit costs 1, w=4 fresh costs 1, and so on.  With
    all arcs full the walk ends by completing its last 1-cycle at the final vertex,
    which `dropLast` does not count, so c = (n-1)!-1 and r = 0.  Hence

        excess = e + l = sum(defect over links) + (#distinct orbits - (n-2)!).

    delta = 0 reproduces C2.  Covers every excess-delta configuration in which no
    1-cycle is split; split-arc cases (R > (n-1)!) are NOT covered.
    """
    from math import factorial

    if max_link is None:
        max_link = N          # the graph has no edges of weight > n
    max_link = min(max_link, N)
    g, cycles, cid, h, inv_shift = build(N)
    NC = len(cycles)
    target = factorial(N - 2)
    orbit_of = {}
    for oi, o in enumerate(orbits_of(h, g.N)):
        for e in o:
            orbit_of[e] = oi
    succ = {w: {i: list(g.succ[w][i]) for i in range(g.N)} for w in range(3, max_link + 1)}
    nodes = 0
    witness = []

    def rec(entry, used_cycles, used_orbits, spent):
        nonlocal nodes
        nodes += 1
        cy = cid[entry]
        if cy in used_cycles:
            return False
        nu = used_cycles | {cy}
        no = used_orbits | {orbit_of[entry]}
        if spent + max(0, len(no) - target) > delta:
            return False
        witness.append(entry)
        if len(nu) == NC:
            if len(no) >= target:
                return True
            witness.pop()
            return False
        last = inv_shift(entry)
        nxt = h(entry)
        if cid[nxt] not in nu and rec(nxt, nu, no, spent):
            return True
        for w in range(3, max_link + 1):
            for y in succ[w][last]:
                if cid[y] in nu:
                    continue
                d = w - 2 - (1 if orbit_of[y] not in no else 0)
                if d < 0 or spent + d > delta:
                    continue
                if rec(y, nu, no, spent + d):
                    return True
        witness.pop()
        return False

    start = g.index(tuple(range(N)))
    return rec(start, set(), set(), 0), list(witness), nodes
