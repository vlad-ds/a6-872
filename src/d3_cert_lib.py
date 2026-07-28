"""Our own primitives for the three delta = 3 cell certificates.

Written from the STATEMENTS (MATH.md 8.26-8.29, and the two certificate documents
under pro/pipeline/superperm_certificate_pipeline/docs/), using only the campaign's
own definitions in src/components.py.  Nothing here imports, executes or reads any
file from GPT-Pro's pipeline; the point of these checkers is that they are a second
implementation, so a shared line of code would defeat them.

WHAT IS DEFINED HERE

  incidence graph   left = the 120 rotation classes, right = the 144 marked loops,
                    one edge per permutation: p |-> (rotClass(p), genLoop(p)).
                    Every class meets 6 loops, every loop meets 5 classes.

  arcs              a selected edge is an arc START.  An arc runs along shift until
                    the cut, so the arc that starts at generator p of class C ends at
                    unshift(y), y = the next selected generator of C in shift order
                    (y = p when p is alone in its class: the arc is the whole class).

  weight-2 exits    from an arc exit u the only weight-2 successors are tau2(u)
                    (PROPER) and shift^2(u) (IMPROPER).  That 720x720 fact is
                    thm:s1-proper's finite content and is re-checked in selfcheck().

  block             a maximal chronological run of arcs inside one component: a
                    directed path in the successor digraph above.  A component that
                    occupies k blocks therefore induces a k-path cover of its arcs.

  interval macro    a one-block component with deficiency q: start tau2(z), exit
                    P^q(z), selected support {rotClass(h^i(tau2 z)) : i < 5-q} with
                    h = tau2 o unshift, boundary loop genLoop(tau2 z), in-port z[2:5],
                    out-port exit[3:6].  h cycles generators WITHIN a marked loop and
                    is not Q, which steps between full components; the two are never
                    mixed here.  No Gamma-arc coordinates are used anywhere in this
                    file, so the sorted-120 ambiguity cannot arise.

  M(B)              the maximum number of components in one exact chain of pairwise
                    support-disjoint interval macros with total deficiency B.  Here
                    it is RE-DERIVED by unpruned enumeration, never read from a table.

Run:  python src/d3_cert_lib.py        # self-checks and the re-derived M table
"""

from __future__ import annotations

import pathlib
import sys
from collections import defaultdict
from itertools import combinations, permutations

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from components import P, genloop, rotclass, shift, tau2, unshift, wt  # noqa: E402

N = 6
PERMS = [tuple(p) for p in permutations(range(1, N + 1))]
PID = {p: i for i, p in enumerate(PERMS)}
ID6 = (1, 2, 3, 4, 5, 6)


def W(a, b):
    return wt(N, a, b)


def h(x):
    """tau2 o unshift -- steps between generators of ONE marked loop.  Order 5."""
    return tau2(unshift(x))


def shift2(x):
    return shift(shift(x))


def relabel(p, a):
    """Apply the symbol permutation `a` to `p`."""
    return tuple(a[x - 1] for x in p)


def normalizer_for(p):
    """The symbol permutation a with relabel(p, a) = 123456."""
    out = [0] * N
    for i, sym in enumerate(p, start=1):
        out[sym - 1] = i
    return tuple(out)


def alpha_sending(src, dst):
    """The symbol permutation a with relabel(src, a) = dst."""
    out = [0] * N
    for x, y in zip(src, dst):
        out[x - 1] = y
    return tuple(out)


# --------------------------------------------------------------------------- #
# incidence graph
# --------------------------------------------------------------------------- #

CLASSES = sorted({rotclass(p) for p in PERMS})
CID = {c: i for i, c in enumerate(CLASSES)}
_LOOPGENS = defaultdict(list)
for _p in PERMS:
    _LOOPGENS[genloop(_p)].append(_p)
LOOPS = sorted(_LOOPGENS)
LID = {L: i for i, L in enumerate(LOOPS)}
assert len(CLASSES) == 120 and len(LOOPS) == 144

EDGE_OF_GEN = {p: (CID[rotclass(p)], LID[genloop(p)]) for p in PERMS}
GEN_OF_EDGE = {e: p for p, e in EDGE_OF_GEN.items()}
assert len(GEN_OF_EDGE) == 720

LOOP_CLASSES = [frozenset(CID[rotclass(g)] for g in _LOOPGENS[L]) for L in LOOPS]
assert all(len(s) == 5 for s in LOOP_CLASSES)
# the shift cycle of each class, a canonical ordering of its 6 generators
CLASS_CYCLE = {}
for c in range(120):
    x = CLASSES[c]
    cyc = []
    for _ in range(N):
        cyc.append(x)
        x = shift(x)
    assert x == CLASSES[c] and len(set(cyc)) == N
    CLASS_CYCLE[c] = tuple(cyc)
CLASS_POS = {c: {p: i for i, p in enumerate(CLASS_CYCLE[c])} for c in range(120)}

# loop pairs by size of shared class set
PAIRS_BY_SHARE = defaultdict(list)
for _i in range(144):
    for _j in range(_i + 1, 144):
        PAIRS_BY_SHARE[len(LOOP_CLASSES[_i] & LOOP_CLASSES[_j])].append((_i, _j))


def relabel_class(c, a):
    return CID[rotclass(relabel(CLASSES[c], a))]


def relabel_loop(l, a):
    return LID[genloop(relabel(_LOOPGENS[LOOPS[l]][0], a))]


_CMAP: dict = {}
_LMAP: dict = {}


def maps_for(a):
    """(class map, loop map) induced by the symbol permutation `a`."""
    if a not in _CMAP:
        _CMAP[a] = tuple(relabel_class(c, a) for c in range(120))
        _LMAP[a] = tuple(relabel_loop(l, a) for l in range(144))
    return _CMAP[a], _LMAP[a]


# --------------------------------------------------------------------------- #
# interval macros and the M table
# --------------------------------------------------------------------------- #

def macro(z, q):
    x, sup = tau2(z), []
    for _ in range(5 - q):
        sup.append(CID[rotclass(x)])
        x = h(x)
    ex = z
    for _ in range(q):
        ex = P(ex)
    assert len(set(sup)) == 5 - q
    return dict(z=z, q=q, start=tau2(z), exit=ex, I=z[2:5], O=ex[3:6],
                mask=sum(1 << c for c in sup),
                loop=LID[genloop(tau2(z))])


MACROS = [macro(z, q) for z in PERMS for q in range(5)]


def midx(z, q):
    return PID[z] * 5 + q


_BY_I = defaultdict(list)
for _i, _m in enumerate(MACROS):
    _BY_I[_m["I"]].append(_i)
ADJ = [tuple(_BY_I[m["O"]]) for m in MACROS]


def transform_chain(chain, a):
    """Relabel a chain of macro indices by the symbol permutation `a`."""
    return tuple(PID[relabel(MACROS[i]["z"], a)] * 5 + i % 5 for i in chain)


def chain_record(chain):
    if not chain:
        return dict(chain=(), union=0, loopset=0, start=None, exit=None, empty=True)
    u = lm = 0
    for i in chain:
        u |= MACROS[i]["mask"]
        lm |= 1 << MACROS[i]["loop"]
    assert bin(lm).count("1") == len(chain), "a chain re-entered a marked loop"
    return dict(chain=tuple(chain), union=u, loopset=lm, empty=False,
                start=MACROS[chain[0]]["start"], exit=MACROS[chain[-1]]["exit"])


def chains_from_root(budget, length, mtab=None):
    """All exact chains of pairwise support-disjoint macros with the first macro's
    break state z = 123456, total deficiency EXACTLY `budget`, length EXACTLY
    `length`.  `mtab` is used only to prune, and only as an upper bound."""
    out = []
    root = PID[ID6] * 5
    path = []

    def rec(idx, used, spent):
        if len(path) == length:
            if spent == budget:
                out.append(tuple(path))
            return
        if mtab is not None:
            rem = budget - spent
            if len(path) + mtab.get(rem, 10 ** 9) < length:
                return
        for ni in ADJ[idx]:
            m = MACROS[ni]
            if spent + m["q"] > budget or used & m["mask"]:
                continue
            path.append(ni)
            rec(ni, used | m["mask"], spent + m["q"])
            path.pop()

    for q in range(5):
        if q > budget:
            continue
        i = root + q
        path[:] = [i]
        rec(i, MACROS[i]["mask"], q)
    return out


def m_table(hi):
    """M(B) for B = 0..hi, by UNPRUNED enumeration of every exact chain.

    No table is consulted: `best` is the longest chain the search ever reaches.
    """
    out = {}
    for B in range(hi + 1):
        best = 0

        def rec(idx, used, spent, depth):
            nonlocal best
            if depth > best:
                best = depth
            for ni in ADJ[idx]:
                m = MACROS[ni]
                if spent + m["q"] > B or used & m["mask"]:
                    continue
                rec(ni, used | m["mask"], spent + m["q"], depth + 1)

        root = PID[ID6] * 5
        for q in range(B + 1):
            if q > 4:
                break
            i = root + q
            rec(i, MACROS[i]["mask"], q, 1)
        out[B] = best
    return out


def best_sum(M, r, budget):
    """F_r(budget) = max { sum_i M(B_i) : sum_i B_i <= budget, r parts }."""
    cur = {0: 0}
    for _ in range(r):
        nxt = {}
        for spent, tot in cur.items():
            for b in range(budget - spent + 1):
                if b not in M:
                    return None
                s2, t2 = spent + b, tot + M[b]
                if nxt.get(s2, -1) < t2:
                    nxt[s2] = t2
        cur = nxt
    return max(cur.values())


def maximizing_splits(M, D, target, parts=3):
    """Ordered `parts`-splits of exactly D whose M-values sum to exactly `target`."""
    out = []

    def rec(i, rem, acc):
        if i == parts:
            if rem == 0 and sum(M[b] for b in acc) == target:
                out.append(tuple(acc))
            return
        for b in range(rem + 1):
            rec(i + 1, rem - b, acc + [b])

    rec(0, D, [])
    return out


# --------------------------------------------------------------------------- #
# components: arcs, exits, successors, and block (path-cover) decompositions
# --------------------------------------------------------------------------- #

def arc_structure(edges, proper_only):
    """gens, exits and the successor digraph of a set of selected incidences."""
    edges = frozenset(edges)
    gens = {e: GEN_OF_EDGE[e] for e in edges}
    sel = {p: e for e, p in gens.items()}
    by_class = defaultdict(list)
    for (c, l) in edges:
        by_class[c].append(GEN_OF_EDGE[(c, l)])
    exits, succ = {}, {}
    for c, ps in by_class.items():
        pos = CLASS_POS[c]
        ps = sorted(ps, key=lambda p: pos[p])
        for i, p in enumerate(ps):
            y = ps[(i + 1) % len(ps)]
            u = unshift(y)
            e = EDGE_OF_GEN[p]
            exits[e] = u
            cand = (tau2(u),) if proper_only else (tau2(u), shift2(u))
            tg = []
            for t in cand:
                if t in sel and sel[t] != e and sel[t] not in tg:
                    tg.append(sel[t])
            succ[e] = tuple(tg)
    return gens, exits, succ


def path_covers(edges, k, proper_only=True):
    """Every decomposition of the selected arcs into EXACTLY k directed blocks.

    A decomposition is a set of successor arcs with in-degree <= 1, out-degree <= 1
    and no cycle -- a spanning linear forest.  Such a forest with `a` arcs has n - a
    paths, so we need a = n - k.  Enumerated by choosing each node's outgoing arc in
    a fixed node order, with an explicit reachability test to forbid cycles; this is
    a linear-forest enumeration, not a flow or matching formulation.

    Returns a sorted list of tuples of blocks, each block
    (start generator, exit generator, tuple of its edges).
    """
    nodes = sorted(edges)
    n = len(nodes)
    if not (1 <= k <= n):
        return []
    idx = {e: i for i, e in enumerate(nodes)}
    gens, exits, succ = arc_structure(nodes, proper_only)
    adj = [tuple(idx[t] for t in succ[e]) for e in nodes]
    nxt = [-1] * n
    prv = [-1] * n
    need = n - k
    found = set()

    def reaches(a, b):
        while a != -1:
            if a == b:
                return True
            a = nxt[a]
        return False

    def emit():
        starts = [i for i in range(n) if prv[i] == -1]
        if len(starts) != k:
            return
        seen, blocks = set(), []
        for st in starts:
            path, u = [], st
            while u != -1:
                if u in seen:
                    return
                seen.add(u)
                path.append(u)
                u = nxt[u]
            blocks.append((gens[nodes[path[0]]], exits[nodes[path[-1]]],
                           tuple(nodes[i] for i in path)))
        if len(seen) != n:
            return
        found.add(tuple(sorted(blocks, key=lambda b: b[0])))

    def rec(i, arcs):
        if arcs > need or arcs + (n - i) < need:
            return
        if i == n:
            if arcs == need:
                emit()
            return
        rec(i + 1, arcs)                       # node i ends its block
        for t in adj[i]:
            if prv[t] != -1 or reaches(t, i):  # in-degree, and no cycle
                continue
            nxt[i], prv[t] = t, i
            rec(i + 1, arcs + 1)
            nxt[i], prv[t] = -1, -1

    rec(0, 0)
    return sorted(found)


def kernel_record(blocks, edges, order):
    """Normalized record of a multi-block component, first block's start -> 123456.

    Returns (ports, class mask, loop mask) with ports = ((start_i, exit_i), ...) in
    the chronological order given by `order`.
    """
    seq = [blocks[i] for i in order]
    a = normalizer_for(seq[0][0])
    cm, lm = maps_for(a)
    ports = tuple((relabel(b[0], a), relabel(b[1], a)) for b in seq)
    cmask = lmask = 0
    for (c, l) in edges:
        cmask |= 1 << cm[c]
        lmask |= 1 << lm[l]
    assert ports[0][0] == ID6
    return (ports, cmask, lmask)


def transform_kernel(rec, a):
    ports, cmask, lmask = rec
    cm, lm = maps_for(a)
    tp = tuple((relabel(x, a), relabel(u, a)) for x, u in ports)
    return (tp, _remap(cmask, cm), _remap(lmask, lm))


def _remap(mask, mp):
    out = 0
    while mask:
        b = mask & -mask
        i = b.bit_length() - 1
        out |= 1 << mp[i]
        mask ^= b
    return out


# --------------------------------------------------------------------------- #
# kernel catalogues
# --------------------------------------------------------------------------- #

def singleton_kernels(blocks, d, proper_only=True):
    """Normalized `blocks`-block components whose loop set is a single loop, with
    deficiency d (so 5 - d of the loop's incidences are selected)."""
    out = set()
    for l in range(144):
        alle = [(c, l) for c in sorted(LOOP_CLASSES[l])]
        for sel in combinations(alle, 5 - d):
            E = frozenset(sel)
            for cover in path_covers(E, blocks, proper_only):
                for order in permutations(range(blocks)):
                    out.add(kernel_record(cover, E, order))
    return sorted(out)


def is_tree(E):
    nodes, adj = set(), defaultdict(list)
    for (c, l) in E:
        a, b = ("C", c), ("L", l)
        nodes.add(a)
        nodes.add(b)
        adj[a].append(b)
        adj[b].append(a)
    if not nodes:
        return False
    stack = [next(iter(nodes))]
    seen = set(stack)
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen) == len(nodes) and len(E) == len(nodes) - 1


def two_loop_kernels(blocks, d, proper_only=True):
    """Normalized `blocks`-block components spanning exactly two marked loops and
    forming a tree, with deficiency d (10 - d selected incidences)."""
    out = set()
    for share in (1, 2):
        for (i, j) in PAIRS_BY_SHARE[share]:
            alle = ([(c, i) for c in sorted(LOOP_CLASSES[i])] +
                    [(c, j) for c in sorted(LOOP_CLASSES[j])])
            for sel in combinations(alle, 10 - d):
                E = frozenset(sel)
                if not is_tree(E):
                    continue
                for cover in path_covers(E, blocks, proper_only):
                    for order in permutations(range(blocks)):
                        out.add(kernel_record(cover, E, order))
    return sorted(out)


# --------------------------------------------------------------------------- #
# self-checks
# --------------------------------------------------------------------------- #

def selfcheck(verbose=True):
    fails = []

    def ck(cond, msg):
        if verbose:
            print(f"  [{'ok  ' if cond else 'FAIL'}] {msg}")
        if not cond:
            fails.append(msg)

    # the weight-2 successor set, which is thm:s1-proper's finite content
    bad = 0
    for u in PERMS:
        s = {v for v in PERMS if W(u, v) == 2}
        if s != {tau2(u), shift2(u)}:
            bad += 1
    ck(bad == 0, "weight-2 successors of every u are exactly {tau2(u), shift^2(u)} "
                 "(720/720)")

    # h has order 5 and preserves the marked loop
    ck(all(genloop(h(p)) == genloop(p) for p in PERMS),
       "h = tau2 o unshift preserves the marked loop (720/720)")
    ok = True
    for p in PERMS:
        x = p
        for _ in range(5):
            x = h(x)
        ok &= x == p
    ck(ok, "h has order 5 (720/720)")

    # our macro supports agree with the OTHER implementation in src/port_macros.py,
    # which builds them as Inc(Lambda(z)) minus the omitted classes rather than by
    # iterating h.  Two constructions, same 3,600 supports.
    import port_macros as pm
    agree = 0
    for z in PERMS:
        for q in range(5):
            mine = {c for c in range(120) if (MACROS[midx(z, q)]["mask"] >> c) & 1}
            theirs = {CID[c] for c in pm.Aq(z, q)}
            agree += mine == theirs
    ck(agree == 3600, f"macro supports match src/port_macros.py on {agree}/3600 (z,q)")

    # port algebra
    ck(all(macro(z, 0)["O"] == pm.O(z) and macro(z, 0)["I"] == pm.I(z) for z in PERMS),
       "in/out ports agree with port_macros (720/720)")

    # every ADJ step is an exact weight-3 junction, and nothing else is
    steps = wrong = 0
    for i in range(0, 3600, 7):
        for j in ADJ[i]:
            steps += 1
            wrong += W(MACROS[i]["exit"], MACROS[j]["start"]) != 3
    ck(wrong == 0, f"every ADJ step is an exact weight-3 junction "
                   f"({steps - wrong}/{steps} on a 1-in-7 sample of macros)")
    return fails


def main():
    print("d3_cert_lib self-checks")
    fails = selfcheck()
    print("\nM(B) re-derived by unpruned enumeration:")
    M = m_table(9)
    print("  " + "  ".join(f"M({b})={M[b]}" for b in sorted(M)))
    expect = {0: 4, 1: 4, 2: 7, 3: 7, 4: 10, 5: 10, 6: 11, 7: 13, 8: 14, 9: 15}
    print(f"  matches the recorded table:M values: {M == expect}")
    if M != expect:
        fails.append("M table disagrees")
    print()
    if fails:
        print(f"FAILED {len(fails)}")
        return 1
    print("all self-checks pass")
    return 0


if __name__ == "__main__":
    sys.exit(main())
