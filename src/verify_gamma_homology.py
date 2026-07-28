"""Verify Pro's claim that the marked-loop design has H_1(X;Z) = Z^9, torsion-free.

X is the 2-complex: 30 vertices and 120 arcs of Gamma (the nonbacktracking
directed-edge graph of K_6), with one 2-cell attached along each of the 144
marked-loop directed 5-cycles.

    Z^144 --d2--> Z^120 --d1--> Z^30

The claim is rank(d2) = 82 with every nonzero Smith invariant factor equal to 1,
so H_1 = ker(d1)/im(d2) = Z^(91-82) = Z^9 with no torsion.

Also checks the claimed S_6 structure: the 40 directed triangles of Gamma
collapse to exactly 10 homology classes indexed by the ten 3+3 partitions of
{1..6}, summing to zero, spanning H_1 over Q, and generating an index-16
sublattice of the integral H_1 lattice.

Everything here is exact integer arithmetic. No external dependencies.
"""
import pathlib
import sys
from fractions import Fraction
from itertools import combinations

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from outer_k6 import ARCS, AID, ADJ, CYC, V  # noqa: E402

FAIL = []


def check(cond, msg):
    print(f"  [{'ok  ' if cond else 'FAIL'}] {msg}")
    if not cond:
        FAIL.append(msg)


# ---------------------------------------------------------------------------
# integer linear algebra
# ---------------------------------------------------------------------------

def rank_q(rows):
    """Exact rank over Q by fraction-free elimination."""
    m = [[Fraction(x) for x in r] for r in rows]
    n_rows, n_cols, r = len(m), len(m[0]) if m else 0, 0
    for c in range(n_cols):
        piv = next((i for i in range(r, n_rows) if m[i][c]), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        pv = m[r][c]
        for i in range(r + 1, n_rows):
            if m[i][c]:
                f = m[i][c] / pv
                m[i] = [a - f * b for a, b in zip(m[i], m[r])]
        r += 1
    return r


def smith_invariants(mat):
    """Smith normal form invariant factors of an integer matrix."""
    m = [list(map(int, row)) for row in mat]
    R, C = len(m), len(m[0]) if m else 0
    inv, t = [], 0
    while t < min(R, C):
        # find a nonzero pivot of minimal absolute value
        best = None
        for i in range(t, R):
            for j in range(t, C):
                if m[i][j] and (best is None or abs(m[i][j]) < abs(m[best[0]][best[1]])):
                    best = (i, j)
        if best is None:
            break
        pi, pj = best
        m[t], m[pi] = m[pi], m[t]
        for row in m:
            row[t], row[pj] = row[pj], row[t]
        while True:
            # clear the column below/above t
            done = True
            for i in range(t + 1, R):
                if m[i][t]:
                    q = m[i][t] // m[t][t]
                    m[i] = [a - q * b for a, b in zip(m[i], m[t])]
                    if m[i][t]:
                        m[t], m[i] = m[i], m[t]
                        done = False
            for j in range(t + 1, C):
                if m[t][j]:
                    q = m[t][j] // m[t][t]
                    for row in m:
                        row[j] -= q * row[t]
                    if m[t][j]:
                        for row in m:
                            row[t], row[j] = row[j], row[t]
                        done = False
            if done:
                break
        inv.append(abs(m[t][t]))
        t += 1
    return inv


# ---------------------------------------------------------------------------
# the complex
# ---------------------------------------------------------------------------

def main():
    print("Gamma and the 2-complex")
    VID = {v: i for i, v in enumerate(V)}
    check(len(V) == 30, f"|V(Gamma)| = {len(V)} (expect 30)")
    check(len(ARCS) == 120, f"|arcs| = {len(ARCS)} (expect 120)")
    check(len(CYC) == 144, f"directed 5-cycles = {len(CYC)} (expect 144)")
    check(all(len(ADJ[v]) == 4 for v in V), "Gamma is 4-regular")
    check(all(len(c) == 5 for c in CYC), "every 2-cell has five arcs")
    inc = [sum(1 for c in CYC if AID[a] in c) for a in ARCS]
    check(set(inc) == {6}, f"each arc lies in {set(inc)} five-cycles (expect 6)")

    # d1: arcs -> vertices.  arc (a,b,c) goes from vertex (a,b) to (b,c).
    d1 = [[0] * len(ARCS) for _ in V]
    for a, (x, y, z) in enumerate(ARCS):
        d1[VID[(x, y)]][a] -= 1
        d1[VID[(y, z)]][a] += 1
    r1 = rank_q(d1)
    check(r1 == 29, f"rank(d1) = {r1} (expect 29, i.e. Gamma connected)")
    cyc_rank = len(ARCS) - r1
    check(cyc_rank == 91, f"cycle-space rank ker(d1) = {cyc_rank} (expect 91)")

    # d2 columns are the 0/1 indicators of the directed 5-cycles.
    d2_cols = []
    for c in CYC:
        col = [0] * len(ARCS)
        for a in c:
            col[a] = 1
        d2_cols.append(col)
    # every 2-cell boundary must be a genuine cycle
    ok = True
    for col in d2_cols:
        for row in d1:
            if sum(r * v for r, v in zip(row, col)) != 0:
                ok = False
                break
    check(ok, "every five-cycle indicator lies in ker(d1)")

    print("\nHomology")
    r2 = rank_q([[d2_cols[j][i] for j in range(len(CYC))] for i in range(len(ARCS))])
    check(r2 == 82, f"rank(d2) = {r2} (expect 82)")
    check(cyc_rank - r2 == 9, f"rank H_1 = {cyc_rank} - {r2} = {cyc_rank - r2} (expect 9)")

    # Express im(d2) in a spanning-tree basis of ker(d1), then take Smith form.
    # Spanning tree of the underlying graph; non-tree arcs index the Z^91 basis.
    parent, seen, tree_arcs = {}, {V[0]}, set()
    stack = [V[0]]
    while stack:
        u = stack.pop()
        for w in ADJ[u]:
            if w not in seen:
                seen.add(w)
                tree_arcs.add(AID[(u[0], u[1], w[1])])
                parent[w] = u
                stack.append(w)
    check(len(seen) == 30, f"spanning tree reaches {len(seen)} vertices")
    nontree = [a for a in range(len(ARCS)) if a not in tree_arcs]
    check(len(nontree) == 91, f"non-tree arcs = {len(nontree)} (expect 91)")

    # A cycle is determined by its non-tree coordinates, so projecting im(d2)
    # onto them is injective on the cycle space: this is the 91 x 144 matrix.
    proj = [[d2_cols[j][a] for j in range(len(CYC))] for a in nontree]
    inv = smith_invariants(proj)
    nz = [d for d in inv if d]
    check(len(nz) == 82, f"Smith form has {len(nz)} nonzero invariant factors (expect 82)")
    check(all(d == 1 for d in nz),
          f"all invariant factors are 1 (distinct values seen: {sorted(set(nz))})")
    print(f"\n  => H_1(X;Z) = Z^{cyc_rank - len(nz)}, torsion-"
          f"{'free' if all(d == 1 for d in nz) else 'FULL'}")

    # Independent SNF via sympy, so the load-bearing step has two implementations.
    try:
        from sympy import Matrix, ZZ
        from sympy.matrices.normalforms import smith_normal_form
        S = smith_normal_form(Matrix(proj), domain=ZZ)
        sd = [S[i, i] for i in range(min(S.shape))]
        # Invariant factors are defined only up to units of Z, i.e. up to sign,
        # and sympy's normalisation of the sign has changed between releases
        # (1.13 leaves a -1 on the diagonal where 1.14 does not).  Comparing
        # |d| is the invariant statement; it is what "torsion-free" means.
        snz = [abs(int(d)) for d in sd if d != 0]
        check(len(snz) == len(nz) and set(snz) == set(abs(d) for d in nz),
              f"sympy SNF agrees up to sign: {len(snz)} factors, "
              f"|values| {sorted(set(snz))}")
    except ImportError:
        print("  [skip] sympy absent; hand-rolled SNF only")

    print("\nThe conservation law's load-bearing step")
    # mu = 1 + d must lie in im(d2).  It does if all-ones is a sum of loop columns:
    # for each marker the 24 marked loops partition the 120 classes.
    from collections import Counter, defaultdict
    from outer_k6 import LSETS, LOOPS
    by_marker = defaultdict(list)
    for i, L in enumerate(LOOPS):
        by_marker[L[0]].append(i)
    allpart = True
    for mk, idxs in sorted(by_marker.items()):
        cover = Counter()
        for i in idxs:
            for cc in LSETS[i]:
                cover[cc] += 1
        allpart &= (len(idxs) == 24 and len(cover) == 120
                    and set(cover.values()) == {1})
    check(allpart, "each marker's 24 marked loops partition the 120 classes, "
                   "so all-ones is in im(d2) and hence d is too -- giving [g] = -[t]")

    print("\nThe S_6 structure on directed triangles")
    tri = []
    for u in V:
        for w in ADJ[u]:
            for t in ADJ[w]:
                if u in ADJ[t] and len({u, w, t}) == 3:
                    arcs = frozenset({AID[(u[0], u[1], w[1])],
                                      AID[(w[0], w[1], t[1])],
                                      AID[(t[0], t[1], u[1])]})
                    if len(arcs) == 3:
                        tri.append(arcs)
    tri = list({t for t in tri})
    check(len(tri) == 40, f"directed triangles = {len(tri)} (expect 40)")

    # classify triangles by the 3-set of symbols they use
    by_set = {}
    for t in tri:
        syms = set()
        for a in t:
            syms.update(ARCS[a])
        by_set.setdefault(frozenset(syms), []).append(t)
    check(all(len(s) == 3 for s in by_set),
          "each directed triangle uses exactly three symbols")
    parts = {}
    for s, ts in by_set.items():
        parts.setdefault(frozenset({s, frozenset(set(range(1, 7)) - s)}), []).extend(ts)
    check(len(parts) == 10,
          f"triangles fall into {len(parts)} 3+3 partition classes (expect 10)")
    check(len(list(combinations(range(6), 3))) // 2 == 10, "there are ten 3+3 partitions")

    # homology classes of the ten partition representatives, in the tree gauge
    def proj_vec(arcset):
        col = [0] * len(ARCS)
        for a in arcset:
            col[a] = 1
        return [col[a] for a in nontree]

    # a triangle is a cycle, so it has a well-defined class in Z^91 / im(d2)
    reps = [proj_vec(next(iter(ts))) for ts in parts.values()]
    # sum of the ten classes should be zero modulo im(d2): test by rank
    tot = [sum(col[i] for col in reps) for i in range(len(nontree))]
    aug = [[proj[i][j] for j in range(len(CYC))] + [tot[i]] for i in range(len(nontree))]
    check(rank_q(aug) == r2, "the ten partition classes sum to zero in H_1")

    # do they span H_1 over Q?  rank(im d2 + ten reps) should be 91
    span = [[proj[i][j] for j in range(len(CYC))] + [c[i] for c in reps]
            for i in range(len(nontree))]
    rs = rank_q(span)
    check(rs == 91, f"im(d2) + ten triangle classes spans rank {rs} (expect 91)")

    # index of the sublattice they generate inside H_1
    lat = [[proj[i][j] for j in range(len(CYC))] + [c[i] for c in reps]
           for i in range(len(nontree))]
    latinv = [d for d in smith_invariants(lat) if d]
    idx = 1
    for d in latinv:
        idx *= d
    check(len(latinv) == 91, f"combined lattice has full rank {len(latinv)}")
    print(f"  index of the triangle sublattice in H_1 = {idx} "
          f"(Pro claims 16){'  MATCH' if idx == 16 else '  DIFFERS'}")
    if idx != 16:
        FAIL.append(f"triangle sublattice index {idx} != 16")

    print()
    if FAIL:
        print(f"FAILED {len(FAIL)}:")
        for f in FAIL:
            print("   -", f)
        return 1
    print("all homology claims verified")
    return 0


if __name__ == "__main__":
    sys.exit(main())
