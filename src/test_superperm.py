"""Checks on the core objects.  Run: python -m pytest src/test_superperm.py -q"""

from itertools import permutations
from math import factorial

import pytest

from superperm import (
    SuperpermGraph,
    palindromic_construction_length,
    graph,
    houston_lower_bound,
    is_superpermutation,
    length_of_waste,
    string_to_path,
    waste_of_length,
)

# Known minimal superpermutations for small n (OEIS A180632: 1, 3, 9, 33, 153, 872).
KNOWN_MIN = {1: 1, 2: 3, 3: 9, 4: 33, 5: 153}
SMALL_WITNESS = {
    1: "1",
    2: "121",
    3: "123121321",
    4: "123412314231243121342132413214321",
}


@pytest.mark.parametrize("n", [1, 2, 3, 4])
def test_small_witnesses_are_superpermutations(n):
    ok, info = is_superpermutation(SMALL_WITNESS[n], n)
    assert ok, info
    assert info["length"] == KNOWN_MIN[n]


def test_verifier_rejects_a_truncated_witness():
    ok, info = is_superpermutation(SMALL_WITNESS[4][:-1], 4)
    assert not ok
    assert info["missing_count"] == 1


def test_verifier_rejects_foreign_symbols():
    ok, info = is_superpermutation(SMALL_WITNESS[3] + "5", 3)
    assert not ok
    assert info["foreign_symbols"] == ["5"]


@pytest.mark.parametrize("n", [3, 4, 5])
def test_out_degree_by_weight_is_k_factorial(n):
    """A permutation has exactly k! successors at weight k, for k < n."""
    g = SuperpermGraph(n)
    for i in range(g.N):
        for w in range(1, n):
            assert len(g.succ[w][i]) == factorial(w), (n, i, w)
        # everything else sits at weight n
        rest = factorial(n) - 1 - sum(factorial(w) for w in range(1, n))
        assert len(g.succ[n][i]) == rest


@pytest.mark.parametrize("n", [3, 4, 5])
def test_weight_is_a_metric(n):
    """Triangle inequality -- this is why a shortest covering walk is a path."""
    g = SuperpermGraph(n)
    for a in range(g.N):
        for b in range(g.N):
            if a == b:
                continue
            for c in range(g.N):
                if c in (a, b):
                    continue
                assert g.weight(a, c) <= g.weight(a, b) + g.weight(b, c)


@pytest.mark.parametrize("n", [3, 4, 5])
def test_one_cycles(n):
    g = SuperpermGraph(n)
    cycles = g.one_cycles()
    assert len(cycles) == factorial(n - 1)
    assert all(len(c) == n for c in cycles)
    assert sorted(x for c in cycles for x in c) == list(range(g.N))
    # each cycle is closed under shift
    for c in cycles:
        for k, node in enumerate(c):
            assert g.shift(node) == c[(k + 1) % n]


@pytest.mark.parametrize("n", [3, 4])
def test_path_string_round_trip(n):
    """path -> string -> path recovers the permutation sequence."""
    g = SuperpermGraph(n)
    path = list(range(g.N))
    s = g.path_to_string(path)
    assert len(s) == g.path_length(path)
    seq = string_to_path(s, n)
    # every permutation of the path appears, in order (extra ones may appear too)
    wanted = ["".join(str(c + 1) for c in g.perm(i)) for i in path]
    it = iter(seq)
    for w in wanted:
        assert any(x == w for x in it), w


def test_waste_bookkeeping():
    assert waste_of_length(872, 6) == 147
    assert waste_of_length(871, 6) == 146
    assert length_of_waste(147, 6) == 872
    assert waste_of_length(153, 5) == 29
    for n in range(2, 8):
        for L in range(100, 130):
            assert length_of_waste(waste_of_length(L, n), n) == L


def test_published_bound_formulas():
    # The Houston/4chan bound is exact at n = 3, 4 ...
    assert houston_lower_bound(3) == 9
    assert houston_lower_bound(4) == 33
    # ... but already one short at n = 5, where the true minimum is 153.
    assert houston_lower_bound(5) == 152
    # At n = 6 it is the current best published lower bound.
    assert houston_lower_bound(6) == 867
    assert houston_lower_bound(7) == 5884
    # The classical recursive construction is 873 at n = 6 -- beaten by 872.
    assert palindromic_construction_length(5) == 153
    assert palindromic_construction_length(6) == 873


def test_lower_bound_is_a_waste_statement():
    """867 <= a(6) is exactly the statement W(6, w) < 720 for w <= 141."""
    assert waste_of_length(houston_lower_bound(6), 6) == 142
    assert length_of_waste(141, 6) == 866


@pytest.mark.slow
def test_n5_optimum_is_153_by_exhaustive_search():
    """End-to-end: the framework's optimum matches A180632(5) = 153.

    The pure-Python solver needs well over 10 minutes here, so this is opt-in:
        pytest -m slow
    The C solver does the same job in 111 s (`./bin_chaffin 5 40`), and
    runs/table_n5.txt is the frozen output.
    """
    from chaffin import chaffin_min_length

    assert chaffin_min_length(5) == 153


def test_n6_table_matches_the_published_distributed_search():
    """Independent replication check against the Egan/Pantone table.

    data/published_W6.txt holds the exact values W(6,0..121) produced by the
    Distributed Chaffin Method Search (~10^8 CPU-hours, 2019-2023).  Every value
    this repo has computed must agree.  A single mismatch means either our
    solver or the transcription is wrong, and nothing downstream can be trusted.
    """
    import pathlib

    root = pathlib.Path(__file__).resolve().parent.parent
    pub_file = root / "data" / "published_W6.txt"
    run_file = root / "runs" / "table_n6.txt"
    if not (pub_file.exists() and run_file.exists()):
        pytest.skip("published table or run output not present")

    pub = []
    for line in pub_file.read_text().splitlines():
        if not line.startswith("#"):
            pub += [int(x) for x in line.split()]
    assert len(pub) == 122 and pub[0] == 6 and pub[121] == 643

    checked = 0
    for line in run_file.read_text().splitlines():
        f = line.split()
        if not f or f[0] != "W":
            continue
        w, v = int(f[2]), int(f[3])
        if w < len(pub):
            assert v == pub[w], f"W(6,{w}): computed {v}, published {pub[w]}"
            checked += 1
    assert checked > 50, f"only {checked} values compared"


# --- chain structure (docs/MATH.md section 8) --------------------------------

def test_h_orbits_have_size_n_minus_1():
    import chains
    for n in (4, 5, 6):
        g, cycles, cid, h, inv = chains.build(n)
        orbs = chains.orbits_of(h, g.N)
        assert all(len(o) == n - 1 for o in orbs), n
        # each orbit touches n-1 DISTINCT 1-cycles
        assert all(len({cid[x] for x in o}) == n - 1 for o in orbs), n


def test_h_orbits_do_not_partition_the_one_cycles_at_n6():
    """Contradicts the folklore '(n-2)! 2-cycles partition the 1-cycles'."""
    import chains
    g, cycles, cid, h, inv = chains.build(6)
    sets = {frozenset(cid[x] for x in o) for o in chains.orbits_of(h, g.N)}
    assert len(sets) == 144
    occ = {}
    for s in sets:
        for c in s:
            occ[c] = occ.get(c, 0) + 1
    assert set(occ.values()) == {6}       # each 1-cycle in 6 orbits, not 1


def test_C2_controls_and_n6_result():
    """n=4 must be SAT (bound is tight there), n=5 UNSAT (bound is 1 short)."""
    import chains
    assert chains.check_C2(4)[0] is True
    assert chains.check_C2(5)[0] is False
    assert chains.check_C2(6)[0] is False   # => a(6) >= 868 conditional on R=120


def test_n4_chain_witness_expands_to_the_real_minimal_superpermutation():
    """The positive control: the machinery must produce a genuine witness."""
    import chains
    from superperm import is_superpermutation
    found, starts, _ = chains.check_C2(4)
    assert found
    g, cycles, cid, h, inv = chains.build(4)
    path = []
    for x in starts:
        cur = x
        for _ in range(3):                 # n-1 one-cycles per chain
            node = cur
            for _ in range(4):             # traverse the 1-cycle fully
                path.append(node)
                node = g.shift(node)
            cur = h(cur)
    assert len(set(path)) == 24
    s = g.path_to_string(path)
    ok, info = is_superpermutation(s, 4)
    assert ok and len(s) == 33, info
    assert s == "123412314231243121342132413214321"


def test_marked_loops_equal_h_orbits():
    """The Raudvere V(L) sets are exactly our h-orbits (MATH.md 8.6.4).

    V n L = { sigma | rotClass (sigma.erase L.1) = L.2 }, i.e. a marked loop is
    (distinguished symbol, rotation class of the other n-1 symbols).  There are
    n*(n-2)! = 144 of them at n = 6, each of size n(n-1) = 30, giving the
    covering bound v >= 720/30 = 24 -- the "(n-2)!" term of the HPV formula.
    """
    import chains

    n = 6
    g, cycles, cid, h, inv_shift = chains.build(n)

    def rotclass(t):
        return min(tuple(t[i:] + t[:i]) for i in range(len(t)))

    vsets = {}
    for i in range(g.N):
        p = g.perm(i)
        for s in range(n):
            key = (s, rotclass(tuple(x for x in p if x != s)))
            vsets.setdefault(key, set()).add(i)

    assert len(vsets) == n * factorial(n - 2) == 144
    assert {len(v) for v in vsets.values()} == {n * (n - 1)} == {30}
    assert g.N // (n * (n - 1)) == factorial(n - 2) == 24

    # the decisive correspondence
    seen = [False] * g.N
    orbit_perm_sets = set()
    for i in range(g.N):
        if seen[i]:
            continue
        o, j = [], i
        while not seen[j]:
            seen[j] = True
            o.append(j)
            j = h(j)
        orbit_perm_sets.add(frozenset(x for y in o for x in cycles[cid[y]]))
    assert orbit_perm_sets == {frozenset(v) for v in vsets.values()}


def test_hpv_bound_arithmetic():
    """p + c + v <= wt + 2 with p=720, c>=119, v>=24 gives exactly 867."""
    n, p, c, v = 6, factorial(6), factorial(5) - 1, factorial(4)
    assert (p, c, v) == (720, 119, 24)
    wt = p + c + v - 2
    assert wt == 861
    assert n + wt == houston_lower_bound(6) == 867


def test_hpv_accounting_on_real_witnesses():
    """The excess identity and e,r,l >= 0 on actual minimal superpermutations.

    Ground-truth calibration of the Raudvere framework (MATH.md 8.6.5):
      n=4: a(4) = HPV(4)   -> e = l = 0 IS achievable (criterion needs n >= 5)
      n=5: a(5) = HPV(5)+1 -> e + l = 1 exactly, so the k=0 claim is tight
    """
    import hpv_defect as H

    from superperm import string_to_path

    cases = {4: SMALL_WITNESS[4], 5: None}
    import pathlib
    root = pathlib.Path(__file__).resolve().parent.parent
    table = root / "runs" / "table_n5.txt"
    if not table.exists():
        pytest.skip(
            "runs/table_n5.txt is a frozen solver output not shipped in the bare clone; "
            "regenerate with `./bin_chaffin 5 40` (see this test's docstring) to enable"
        )
    for line in table.read_text().splitlines():
        f = line.split()
        if f and f[0] == "W" and f[2] == "29":
            cases[5] = f[6]
    assert cases[5] and len(cases[5]) == 153

    expected = {4: (0, 0, 0), 5: (1, 0, 0)}
    for n, s in cases.items():
        tools = H.make(n)
        acc = H.Accounting(n, tools)
        verts = [tuple(int(ch) for ch in w) for w in string_to_path(s, n)]
        p, c, v = acc.stats(verts)
        wtW = sum(acc.wt(verts[i], verts[i + 1]) for i in range(len(verts) - 1))
        hpv = houston_lower_bound(n)
        e, r, l = wtW + 2 - (p + c + v), c - (factorial(n - 1) - 1), v - factorial(n - 2)
        assert (e, r, l) == expected[n], (n, e, r, l)
        assert e >= 0 and r >= 0 and l >= 0
        assert n + wtW == hpv + e + r + l          # the excess identity, exactly
        assert p == factorial(n)
    # the criterion's content: e + l = 0 at n=4 (bound tight), 1 at n=5 (+1)
    assert expected[4][0] + expected[4][2] == 0
    assert expected[5][0] + expected[5][2] == 1


def test_defect_nonneg_on_small_proper_walks():
    """The crux lemma defect_nonneg, exhaustively at n=4 to depth 5."""
    import hpv_defect as H

    n = 4
    tools = H.make(n)
    acc = H.Accounting(n, tools)
    succ = H.proper_successors(n, tools)
    report: dict = {}
    H.exhaustive(acc, succ, tools[0], 5, report)
    assert report["walks"] > 100_000
    assert not report.get("defect_violations")
    assert not report.get("monovariant_violations")


def test_genloop_identity_underpinning_defect_nonneg():
    """genLoop(tau2(v)) == genLoop(shift(v)) -- the crux of the defect >= 0 proof.

    Both words end in v[0], and (v2,v3,v4,v5,v1) is a left rotation of
    (v1,v2,v3,v4,v5), so the rotation classes coincide.  See MATH.md 8.7.4.
    """
    from itertools import permutations as P

    def rotclass(t):
        return min(tuple(t[i:] + t[:i]) for i in range(len(t))) if t else ()

    def genloop(s):
        return (s[-1], rotclass(s[:-1]))

    for n in (4, 5, 6):
        for p in P(range(1, n + 1)):
            v = tuple(p)
            assert genloop(v[2:] + (v[1], v[0])) == genloop(v[1:] + v[:1]), (n, v)


def test_defect_bounds_are_in_zero_one():
    """dc, dv in {0,1}: a new vertex completes at most its own class and adds at
    most one active-loop value.  This is what gives d >= w - 3."""
    import hpv_defect as H

    n = 4
    tools = H.make(n)
    acc = H.Accounting(n, tools)
    succ = H.proper_successors(n, tools)
    rng = __import__("random").Random(7)
    for _ in range(200):
        path = [rng.choice(tools[0])]
        for _ in range(30):
            nxt = [v for v in succ[path[-1]] if v not in path]
            if not nxt:
                break
            path.append(rng.choice(nxt))
        for i in range(len(path) - 1):
            p0, c0, v0 = acc.stats(path[: i + 1])
            p1, c1, v1 = acc.stats(path[: i + 2])
            assert p1 - p0 == 1
            assert 0 <= c1 - c0 <= 1
            assert 0 <= v1 - v0 <= 1


def test_proof_868_step3_unique_entry_points():
    """Steps 3-4 of docs/PROOF_868.md: each 1-cycle has exactly one valid entry.

    A block B is a marked loop L; sigma in B has genLoop(sigma) = B iff its last
    symbol is L[0].  Each 1-cycle holds n permutations with n DISTINCT last
    symbols, so exactly one qualifies -- hence a 1-cycle is enterable only once
    and must be traversed in full.
    """
    import chains

    def rotclass(t):
        return min(tuple(t[i:] + t[:i]) for i in range(len(t))) if t else ()

    def genloop(s):
        return (s[-1], rotclass(s[:-1]))

    n = 6
    g, cycles, cid, h, inv = chains.build(n)
    # every 1-cycle has n distinct last symbols
    for cyc in cycles:
        assert len({g.perm(x)[-1] for x in cyc}) == n
    # every block has exactly n-1 = 5 valid entry points, one per 1-cycle
    for o in chains.orbits_of(h, g.N):
        L = genloop(g.perm(o[0]))
        block = [x for y in o for x in cycles[cid[y]]]
        assert len(block) == n * (n - 1) == 30
        entries = [x for x in block if genloop(g.perm(x)) == L]
        assert len(entries) == n - 1 == 5
        assert len({cid[x] for x in entries}) == 5      # one per 1-cycle


def test_proof_868_step1_partition_arithmetic():
    """Step 1: l = 0 forces the 24 entered blocks to partition S_6."""
    from math import factorial
    assert factorial(4) * (6 * 5) == factorial(6) == 720   # 24 blocks x 30 = 720
    assert 6 * factorial(4) == 144                          # total marked loops


def test_houston_872_is_a_genuine_superpermutation():
    """The published record witness, verified from the raw string."""
    import pathlib
    from superperm import is_superpermutation

    f = pathlib.Path(__file__).resolve().parent.parent / "data" / "houston_872_raw.txt"
    if not f.exists():
        pytest.skip("houston_872_raw.txt not present")
    ok, info = is_superpermutation(f.read_text().strip(), 6)
    assert ok and info["length"] == 872 and info["waste"] == 147


def test_saturation_no_fourth_statistic():
    """Every edge of Houston's 872 has defect 0 (MATH.md 8.9).

    This is what makes a fourth counting statistic impossible: any u with du >= 0
    per edge and covering floor F telescopes to F - 1 <= sum(du) <= e = 0, so
    F <= 1 and the gain is zero.  867 is the ceiling of the per-edge frame.
    """
    import pathlib

    import hpv_defect as H
    from superperm import string_to_path

    f = pathlib.Path(__file__).resolve().parent.parent / "data" / "houston_872_raw.txt"
    if not f.exists():
        pytest.skip("houston_872_raw.txt not present")
    s = f.read_text().strip()
    acc = H.Accounting(6, H.make(6))
    verts = [tuple(int(ch) for ch in w) for w in string_to_path(s, 6)]
    assert len(verts) == len(set(verts)) == 720          # it is a SIMPLE path
    p, c, v = acc.stats(verts)
    wt = sum(acc.wt(verts[i], verts[i + 1]) for i in range(len(verts) - 1))
    assert (p, c, v, wt) == (720, 119, 29, 866)
    assert p + c + v == wt + 2                          # monovariant is TIGHT
    e, r, l = wt + 2 - (p + c + v), c - 119, v - 24
    assert (e, r, l) == (0, 0, 5)
    assert 6 + wt == houston_lower_bound(6) + e + r + l == 872
    assert set(acc.defects(verts)) == {0}               # EVERY edge tight


def test_r_is_identically_zero_on_covering_simple_paths():
    """Claim 8.8.2: c = (n-1)!-1 exactly, so r == 0 unconditionally."""
    import pathlib

    import hpv_defect as H
    from superperm import string_to_path

    root = pathlib.Path(__file__).resolve().parent.parent
    cases = [(4, SMALL_WITNESS[4])]
    for name, n in (("houston_872_raw.txt", 6), ("superperm_n6_873.txt", 6)):
        f = root / "data" / name
        if f.exists():
            cases.append((n, f.read_text().strip()))
    for n, s in cases:
        acc = H.Accounting(n, H.make(n))
        verts = [tuple(int(ch) for ch in w) for w in string_to_path(s, n)]
        if len(verts) != len(set(verts)):
            continue                      # only simple paths are in scope
        _, c, _ = acc.stats(verts)
        assert c == factorial(n - 1) - 1, (n, c)


def test_incidence_decomposition_beta_le_e():
    """e = beta + eta with beta,eta >= 0 (GPT-Pro topological receipt).

    beta is the cycle rank of the bipartite incidence graph D(P) on
    (rotation classes) x (entered marked loops), one edge per maximal arc.  It is
    NOT a per-edge additive statistic, so the saturation theorem of MATH.md 8.9
    does not apply to it.  Independently reproduces the GPT calibration table:
    Houston's 872 is a FOREST with 4 components whose edge counts are 125/10/5/5.
    """
    import pathlib

    import incidence

    root = pathlib.Path(__file__).resolve().parent.parent
    d4 = incidence.analyse(SMALL_WITNESS[4], 4)
    assert (d4["e"], d4["beta"], d4["eta"], d4["kappa"]) == (0, 0, 0, 2)

    h = root / "data" / "houston_872_raw.txt"
    if h.exists():
        d = incidence.analyse(h.read_text().strip(), 6)
        assert d["simple"] and d["length"] == 872
        assert (d["e"], d["r"], d["l"]) == (0, 0, 5)
        assert d["kappa"] == 4 and d["beta"] == 0 and d["eta"] == 0
        # a forest: edges = vertices - 1 per component
        assert sorted(x - 1 for x in d["comp_sizes"]) == [5, 5, 10, 125]
        assert d["s"] == 25 == 5 * d["l"]          # split tax saturated exactly
        assert d["kappa"] == 24 - 4 * d["l"]       # the saturated-case formula

    for name in ("superperm_n6_873.txt",):
        f = root / "data" / name
        if f.exists():
            d = incidence.analyse(f.read_text().strip(), 6)
            assert d["beta"] <= d["e"] and d["eta"] >= 0
            assert d["frag"] <= d["e"]             # h-interval fragmentation bound


def test_port_theorem_lemmas():
    """The Q^4=1 port theorem's load-bearing lemmas, verified exhaustively.

    GPT-Pro's structural proof that (e,l)=(0,1) is empty at n=6 rests on three
    finite lemmas plus Q having order 4.  All are checked over all 720
    permutations / 120 oriented triples.  See docs/PROOF_869.md.
    """
    import port_theorem as pt

    for name, fn in (("Q order", pt.test_Q_order),
                     ("L1 skip", pt.test_L1),
                     ("L2 port", pt.test_L2),
                     ("L3 four-wall", pt.test_L3),
                     ("calibration", pt.test_calibration)):
        ok, msg = fn()
        assert ok, f"{name}: {msg}"


def test_port_theorem_is_tight_on_houston():
    """kappa <= n-2 and l >= (n-3)!-1 are EXACTLY attained by the record 872.

    This is the strongest available consistency check: the theorem's two
    inequalities are equalities on the real witness, and its n=5 instance
    (l >= 1, kappa = 3) is exactly what the six known (0,1) minimal 153s realise
    -- so it does not falsely prove a(5) >= 154.
    """
    import pathlib

    import incidence

    f = pathlib.Path(__file__).resolve().parent.parent / "data" / "houston_872_raw.txt"
    if not f.exists():
        pytest.skip("houston witness not present")
    d = incidence.analyse(f.read_text().strip(), 6)
    n = 6
    assert d["e"] == 0 and d["s"] == 5 * d["l"]          # saturated, e = 0
    assert d["kappa"] == n - 2 == 4                      # the port bound, attained
    assert d["l"] == factorial(n - 3) - 1 == 5           # the l bound, attained
    assert d["kappa"] == factorial(n - 2) - (n - 2) * d["l"]
    # and the (0,4) corollary
    assert factorial(4) - 4 * 4 == 8 > n - 2             # kappa would be 8 > 4


def test_kappa_formula_with_delta_term():
    """kappa = (n-2)! - (n-2)l + Delta + beta, where Delta = (n-1)l - s.

    THE GAP THIS TEST USED TO HAVE, and no longer has: it built its own case list
    from data/ -- all of it saturated -- and then asserted that no Delta > 0
    witness exists.  One has been bundled since 2026-07-28
    (witnesses/872_nonsaturated_counterexample.txt, word sha256 0beb1c3e...,
    (e,l,s) = (0,5,23), Delta = 2, beta = 0, kappa = 6).  The universe here is now
    components.load_cases(), which contains it, and the test asserts the opposite
    of the old claim: a Delta > 0 witness IS present, and the earlier Delta-free
    formula is WRONG on it (it predicts kappa = 4).  MATH.md 8.10 CORRECTION;
    ERRATA.md, thm:872-saturated (withdrawn).
    """
    import components as C
    import incidence

    checked, unsaturated = 0, []
    for name, n, s in C.load_cases():
        d = incidence.analyse(s, n)
        delta = (n - 1) * d["l"] - d["s"]
        assert d["kappa"] == factorial(n - 2) - (n - 2) * d["l"] + delta + d["beta"], name
        checked += 1
        if delta:
            unsaturated.append(name)
            # the discriminating step: the Delta-free formula fails here
            assert d["kappa"] != factorial(n - 2) - (n - 2) * d["l"] + d["beta"], name
    assert checked >= 12, f"expected at least 12 witnesses, saw {checked}"
    assert unsaturated, ("no Delta>0 witness in load_cases() -- this test has "
                         "stopped discriminating the +Delta term")


def test_reset_theorem_and_transfer_convention_on_all_loaded_witnesses():
    """The reset bound and the CORRECTED transfer convention, on load_cases().

    SCOPE IS THE NAME: this runs on every case components.load_cases() returns,
    and asserts below that that universe still contains the object which
    distinguishes the correct theorem from the obsolete one.

    The RAW bound kappa <= (n-2)(1+eta) holds only for reset-good objects.  It is
    refuted by witnesses/872_nonsaturated_counterexample.txt, where kappa = 6,
    eta = 0 and (n-2)(1+eta) = 4.  The unconditional form charges the deficient or
    cyclic components separately, kappa <= (n-1)h_reset + (n-2)(1+eta) with
    h_reset <= Delta + beta -- paper App. C.1, MATH.md 8.23.1, ERRATA.md.

    The break state is the VIRTUAL state z = S^g(physical exit), not the exit
    (MATH.md 8.19.1).  Both distinctions are invisible on saturated witnesses, so
    the Delta = 2 counterexample is pinned here by exact value.
    """
    import pathlib

    import components as C

    seen, checked, unsaturated = set(), 0, 0
    for name, n, s in C.load_cases():
        if name in seen:
            continue
        seen.add(name)
        pth = C.Path(s, n)
        checked += 1
        h = pth.h_reset()
        unsaturated += (h > 0)

        # per-edge defects are a genuine decomposition of e
        assert sum(pth.defect) == pth.e, name

        # the theorem, unconditionally -- and the raw form exactly where its
        # reset-good hypothesis is met
        assert h <= pth.Delta + pth.beta, (name, h, pth.Delta, pth.beta)
        assert pth.kappa <= (n - 1) * h + (n - 2) * (1 + pth.eta), \
            (name, pth.kappa, h, pth.eta)
        if h == 0:
            assert pth.kappa <= (n - 2) * (1 + pth.eta), (name, pth.kappa, pth.eta)

        # the pinned convention: entry = tau2(z) on the VIRTUAL break state
        assert pth.one_face() == [], (name, pth.one_face())

        # eta splits into conn/int/rev exactly
        assert pth.eta_conn + pth.eta_int + pth.eta_rev == pth.eta, name

        # transfers are powers of P except at genuine fresh resets, and where a
        # power fits it is exactly P^{Delta_H}
        for t in pth.transfers():
            if t["d"] is not None:
                assert t["d"] == t["Delta_H"], (name, t)

        # phase cells: the first, plus one per eta charge, plus one per reset
        # component -- the same charging as App. C.1
        cells = {pth.phase_cell(pth.virtual_break_state(r))
                 for r in pth.component_runs}
        assert len(cells) <= 1 + pth.eta + h, (name, len(cells), pth.eta, h)

    assert checked >= 12, f"expected at least 12 witnesses, saw {checked}"
    assert unsaturated >= 1, ("the Delta>0 witness is missing from load_cases(); "
                              "this test is then a saturated-sector check only")

    # Mandatory positive-gap regression fixture, pinned to exact values.
    root = pathlib.Path(__file__).resolve().parent.parent
    f = root / "witnesses" / "872_nonsaturated_counterexample.txt"
    p = C.Path(f.read_text().strip(), 6)
    assert (p.e, p.l, p.s, p.Delta, p.beta, p.kappa, p.eta) == (0, 5, 23, 2, 0, 6, 0)
    assert p.h_reset() == 1
    assert p.kappa == 6 > 4 == (6 - 2) * (1 + p.eta)       # the raw bound really fails
    assert p.kappa <= 5 * p.h_reset() + 4 * (p.eta + 1) == 9
    run = next(r for r in p.component_runs if p.cinfo[r["comp"]]["Delta"] == 2)
    assert run["entry"] == (4, 1, 2, 3, 5, 6)              # 412356
    assert run["exit"] == (6, 2, 3, 5, 4, 1)               # 623541, the PHYSICAL exit
    z = p.virtual_break_state(run)
    assert z == (6, 5, 4, 1, 2, 3)                         # 654123 = S^2(exit)
    assert C.P(C.P(z)) == run["exit"]                      # physical exit = P^2(z)
    assert C.P(C.P(run["exit"])) == (6, 4, 1, 2, 3, 5)     # 641235: the discarded state
    assert C.tau2(z) == run["entry"]
    assert {"".join(map(str, t)) for t in p.cinfo[run["comp"]]["classes"]} == \
        {"123546", "123564", "162354"}                     # = A_2(654123)
    assert [t["d"] for t in p.transfers()] == [0, 0, 0, 2, 0]


def test_reset_theorem_reproduces_a4_and_a5_exactly():
    """l = 0 forces kappa = (n-2)!, hence eta >= (n-3)! - 1.

    The resulting length bound must be ATTAINED at n = 4 and n = 5, otherwise the
    theorem proves too much and would falsely raise a(5) above 153.
    """
    from math import factorial as f

    def hpv(n):
        return f(n) + f(n - 1) + f(n - 2) + n - 3

    assert (hpv(4), hpv(5), hpv(6)) == (33, 152, 867)

    for n, known in ((4, 33), (5, 153)):
        kappa = f(n - 2)                       # l = 0 => (n-2)! full stars
        eta_min = -(-kappa // (n - 2)) - 1     # ceil(kappa/(n-2)) - 1
        assert eta_min == f(n - 3) - 1, (n, eta_min)
        assert hpv(n) + eta_min == known, (n, hpv(n) + eta_min, known)

    # at n = 6 the same argument closes the whole l = 0 column, for every e
    assert f(4) // 4 - 1 == 5
    assert hpv(6) + 5 == 872


def test_873_eta_splits_as_five_resets_plus_one_closure_cost():
    """Pro called this the single most useful witness calculation.  MATH.md 8.13.4."""
    import pathlib

    import components as C

    f = pathlib.Path(__file__).resolve().parent.parent / "data" / "superperm_n6_873.txt"
    if not f.exists():
        return
    pth = C.Path(f.read_text().strip(), 6)
    assert (pth.e, pth.beta, pth.eta, pth.kappa, pth.l) == (6, 0, 6, 24, 0)
    assert (pth.eta_conn, pth.eta_int, pth.eta_rev) == (6, 0, 0)

    fresh = [t for t in pth.transfers() if t["d"] is None]
    assert len(fresh) == 5, len(fresh)
    cells = {pth.phase_cell(b["exit"]) for b in pth.blocks}
    assert len(cells) == 6 == 1 + len(fresh)

    # the surplus unit: one crossing edge carries defect 2 but buys one reset
    carriers = [r for r in pth.crossings if r["defect"]]
    assert len(carriers) == 5
    assert sum(r["defect"] for r in carriers) == 6
    assert sorted(r["defect"] for r in carriers) == [1, 1, 1, 1, 2]


def test_pro_interval_gap_macro_tables():
    """GPT-Pro's Tests A and B, reproduced independently.  MATH.md 8.14.

    Test A is Lemma 3 (no exact chain of 5 distinct ordinary components).
    Test B's M(B) is what kills the (0,4) column at low deficiency.
    """
    import port_macros as pm

    assert pm.selfcheck()

    by_len, best, _ = pm.enumerate_chains(qmax=1, budget=None, pairwise=True)
    assert dict(sorted(by_len.items())) == {1: 2, 2: 6, 3: 4, 4: 4}
    assert best == 4, best

    expected_M = {0: 4, 1: 4, 2: 7, 3: 7, 4: 10, 5: 10}
    for B, want in expected_M.items():
        _, got, total = pm.enumerate_chains(qmax=4, budget=B, pairwise=True)
        assert got == want, (B, got, want)
        if B == 4:
            assert total == 536, total          # Pro's own prefix count


def test_zero_four_column_dead_at_low_deficiency():
    """e = 0 has eta = 0, so the whole route is ONE exact chain of 8+Delta macros
    with exposed-gap budget Delta.  M(Delta) < 8 + Delta kills the stratum.

    Pro derived only Delta = 4; extending its table kills 5..9 as well, and with
    it Pro's own #2 ranked construction target (0,4,5,0,0).  MATH.md 8.14.3.
    """
    import port_macros as pm

    known = {4: 10, 5: 10, 6: 11, 7: 13, 8: 14, 9: 15}
    for D, want in known.items():
        _, got, _ = pm.enumerate_chains(qmax=4, budget=D, pairwise=True)
        assert got == want, (D, got, want)
        assert got < 8 + D, (D, got)           # the stratum is dead


def test_profile_table_reproduces_the_verified_delta_1_result():
    """The profile bound must report delta = 1 EMPTY.

    delta = 1 is the one n=6 stratum we have verified empty independently (two
    engines for (1,0), a clean-room contracted exhaustive at 764,192,583 nodes for
    (0,1)).  So this is an n=6 ground-truth calibration of the packet
    decomposition, not just an n=5 one.  MATH.md 8.15.5.
    """
    import profile_table as pt

    for delta in (1, 2, 3):
        rows = [r for r in pt.analyse(delta) if r["Delta"] <= 5 * r["l"]]
        assert rows, delta
        alive = [r for r in rows if not r["dead"] and not r["unknown"]]
        unknown = [r for r in rows if r["unknown"]]
        assert not alive, (delta, alive)
        assert not unknown, (delta, unknown)


def test_profile_table_delta_4_survivors():
    """The eight live 871 profiles, and the seven undetermined ones.  MATH.md 8.15.2."""
    import profile_table as pt

    rows = [r for r in pt.analyse(4) if r["Delta"] <= 5 * r["l"]]
    alive = {(r["e"], r["l"], r["Delta"], r["beta"])
             for r in rows if not r["dead"] and not r["unknown"]}
    assert alive == {
        (2, 2, 8, 0), (2, 2, 10, 0),
        (1, 3, 8, 0), (1, 3, 11, 0), (1, 3, 12, 0),
        (1, 3, 13, 0), (1, 3, 14, 0), (1, 3, 15, 0),
        (0, 4, 14, 0),
    }, sorted(alive)

    # (4,0) and (3,1) are dead outright; (0,4) is undetermined past Delta = 13
    for prof in ((4, 0), (3, 1)):
        same = [r for r in rows if (r["e"], r["l"]) == prof]
        assert same and all(r["dead"] for r in same), prof
    # with the M table completed in C, (0,4) is decided everywhere: Delta = 14 alive,
    # all others dead, and Delta >= 21 dead by the counting bound M(B) <= 24 + B/5.
    assert not [r for r in rows if r["unknown"]]


def test_M_table_gap_reaches_eight_exactly_once():
    """(0,4) at deficiency Delta survives iff M(Delta) >= Delta + 8.

    The verified gap M(B) - B is 4,3,5,4,6,5,5,6,6,6,6,6,7,6 -- max 7, so every
    Delta <= 13 is dead, and `M(B) <= B + 6` is FALSE (M(12) = 19).  MATH.md 8.15.3.
    """
    import profile_table as pt

    gaps = {B: M - B for B, M in pt.M.items()}
    assert max(gaps.values()) == 8, gaps
    assert gaps[12] == 7                      # refutes M(B) <= B + 6
    assert gaps[14] == 8                      # refutes M(B) <= B + 7 as well
    # the gap reaches 8 at B = 14 and NOWHERE else, so (0,4) survives only there
    assert [B for B, g in gaps.items() if g >= 8] == [14]
    # Delta >= 21 needs no table: |A_q| = 5 - q and supports are disjoint, so
    # 5*M(B) - B <= 120, and (0,4) survival needs 8 + D <= 24 + D/5 i.e. D <= 20
    for B, M in pt.M.items():
        assert 5 * M - B <= 120, (B, M)


def test_non_simple_parse_is_flagged_not_silently_reported():
    """R, s, Delta, beta are PARSE-dependent; e and l are string invariants.

    GPT-Pro's length-2867 unsaturated vector recovers from its string as 858 vertices
    with only 720 distinct, giving R = 550, where Pro's own accounting of the
    720-vertex path it constructed gives R = 533.  Both are right about their own
    object.  Our instrumentation must never report such a walk as a framework
    instance.  MATH.md 8.16 / components.Path docstring.
    """
    import pathlib

    import pytest as _pytest

    import components as C

    root = pathlib.Path(__file__).resolve().parent.parent
    f = root / "data" / "from_gpt" / "unsaturated_n6_test_vector.txt"
    if not f.exists():
        return
    s = f.read_text().strip()

    p = C.Path(s, 6)
    assert not p.simple, "expected the wasteful vector to parse non-simply"
    with _pytest.raises(ValueError):
        C.Path(s, 6, strict=True)

    # the invariants really are invariant: length = 867 + e + l holds even here
    assert p.length == 867 + p.e + p.l == 2867
    assert (p.p, p.c, p.v) == (720, 119, 144)

    # and our two real witnesses are simple, so strict mode accepts them
    for fn in ("houston_872_raw.txt", "superperm_n6_873.txt"):
        g = root / "data" / fn
        if g.exists():
            assert C.Path(g.read_text().strip(), 6, strict=True).simple


def _block_stats(p):
    """(B, x) for a Path: B = maximal weight-2 blocks, x = boundary excess over 3."""
    inter = [w for (w, dp, dc, dv) in p.dpcv if w >= 2]
    B = 1 + sum(1 for w in inter if w >= 3)
    x = sum(w - 3 for w in inter if w >= 3)
    return B, x


def test_block_component_confinement_identities():
    """GPT-Pro's confinement theorem, MATH.md 8.22.

    B >= kappa = v - s + beta, and B + x = v - s + e, so B = v-s+j and x = e-j
    with 0 <= j <= e.  These are independent of the interval-gap model, the packet
    decomposition and the clean-component q-reduction -- all of which broke.
    Houston is the severe case: s = 25 with a 125-arc block spanning 25 loops, and
    the theorem pins B = v - s = 4 exactly.
    """
    import components as C

    checked, seen = 0, set()
    for name, n, s in C.load_cases():
        p = C.Path(s, n)
        if not p.simple:
            continue
        B, x = _block_stats(p)
        v, ss, k, b, e = p.v, p.s, p.kappa, p.beta, p.e
        assert k == v - ss + b, (name, k, v, ss, b)
        assert B >= k, (name, B, k)
        assert B + x == v - ss + e, (name, B, x, v, ss, e)
        j = B - (v - ss)
        assert 0 <= j <= e, (name, j, e)
        assert x == e - j, (name, x, e, j)
        seen.add((n, v, ss, B, x))
        checked += 1
    assert checked >= 9, checked

    # the two n=6 anchors, and the n=5 (0,1) prediction B = v - s = 3
    assert (6, 29, 25, 4, 0) in seen, "Houston must sit at B = v - s = 4"
    assert (6, 24, 0, 24, 6) in seen, "our 873 must sit at B = 24, x = 6"
    assert (5, 7, 4, 3, 0) in seen, "n=5 (0,1) must sit at B = 3"


def test_unconditional_cell_counts():
    """Every (e,l,s) cell has exactly e+1 values of B, so delta = 2,3,4 give
    26 / 60 / 115 cells; minus the l=0 rows (dead unconditionally) that is 189
    cells deciding a(6) with no conditional hypothesis.  MATH.md 8.22.4.
    """
    counts = {}
    for delta in (2, 3, 4):
        counts[delta] = sum((5 * l + 1) * (delta - l + 1) for l in range(delta + 1))
    assert counts == {2: 26, 3: 60, 4: 115}, counts

    l0 = {delta: 1 * (delta + 1) for delta in (2, 3, 4)}      # l = 0 rows
    assert l0 == {2: 3, 3: 4, 4: 5}
    assert sum(counts.values()) - sum(l0.values()) == 189

    # (0,4): e = 0 forces j = x = 0, hence B = v - s = 28 - s = 8 + Delta exactly
    for Delta in range(0, 21):
        s = 20 - Delta
        assert 28 - s == 8 + Delta


def test_safe_bound_reproduces_pro_anomaly_sectors():
    """Pro's safe bound (2) must reopen exactly (2,1) Delta=0..5 and
    (1,2) Delta in {6,8,9,10} at delta = 3, and leave delta <= 2 dead.
    MATH.md 8.20.2.  This is the code the audit found missing.
    """
    import profile_table as pt

    def live(delta):
        out = []
        for l in range(delta + 1):
            e = delta - l
            for D in range(5 * l + 1):
                s = 5 * l - D
                for beta in range(e + 1):
                    eta = e - beta
                    if beta > 0 and s < beta + 1:
                        continue
                    kappa = 24 - 4 * l + D + beta
                    cap = pt.safe_cap(eta, D)
                    if cap is not None and cap >= kappa:
                        out.append((e, l, D))
        return out

    assert live(1) == [], live(1)
    assert live(2) == [], live(2)
    d3 = {(e, l): sorted({D for (a, b, D) in live(3) if (a, b) == (e, l)})
          for (e, l, _) in live(3)}
    assert d3.get((2, 1)) == [0, 1, 2, 3, 4, 5], d3
    assert d3.get((1, 2)) == [6, 8, 9, 10], d3
    assert d3.get((0, 3)) is None, d3          # (0,3) still dies
    assert set(d3) - {(3, 0), (2, 1), (1, 2)} == set(), d3   # (3,0) is l=0


def test_confinement_cell_enumeration():
    """189 cells decide a(6), 26/60/115 before removing l=0.  MATH.md 8.22.4."""
    import profile_table as pt

    with_l0 = {d: len(pt.confinement_cells(d, drop_l0=False)) for d in (2, 3, 4)}
    assert with_l0 == {2: 26, 3: 60, 4: 115}, with_l0
    without = {d: len(pt.confinement_cells(d)) for d in (2, 3, 4)}
    assert without == {2: 23, 3: 56, 4: 110}, without
    assert sum(without.values()) == 189

    for d in (2, 3, 4):
        for c in pt.confinement_cells(d):
            assert c["B"] + c["x"] == c["v"] - c["s"] + c["e"]
            assert 0 <= c["j"] <= c["e"]
            assert c["Delta"] == 5 * c["l"] - c["s"]
    # e = 0 forces a single B, which is why every (0,l) analysis was one chain
    for c in pt.confinement_cells(4):
        if c["e"] == 0:
            assert c["j"] == 0 and c["x"] == 0 and c["B"] == 8 + c["Delta"]


def test_pro_filters_do_not_kill_anything_that_exists():
    """F1 and F2 must admit every object known to exist, and they are TIGHT.

    n=4's minimum, both n=5 minimal strata and Houston's 872 all attain BOTH
    filters with equality; only our 873 has slack.  Houston is the severe case
    (s=25, a 125-arc block spanning 25 loops) and it sits exactly on F2 at 20>=20.
    MATH.md 8.23.
    """
    from math import factorial as f

    import profile_table as pt

    # (name, n, Delta, delta, j, beta, expect_equality)
    cases = [("n=4 min 33", 4, 0, 0, 0, 0, True),
             ("n=5 (1,0)", 5, 0, 1, 0, 0, True),
             ("n=5 (0,1)", 5, 0, 1, 0, 0, True),
             ("Houston 872", 6, 0, 5, 0, 0, True),
             ("our 873", 6, 0, 6, 0, 0, False)]
    for name, n, D, delta, j, b, eq in cases:
        assert pt.filter_F1(n, D, delta), name
        assert pt.filter_F2(n, D, delta, j, b), name
        if eq:
            assert D + delta == f(n - 3) - 1, name
            assert ((n - 3) * D + (n - 2) * delta + (n - 1) * (j - b)
                    == f(n - 2) - (n - 2)), name


def test_pro_filters_eliminate_forty_cells():
    """189 -> 149, with 11 / 15 / 14 killed at delta = 2 / 3 / 4.  MATH.md 8.23."""
    import profile_table as pt

    killed, remain = {}, {}
    for delta in (2, 3, 4):
        all_c = pt.confinement_cells(delta)
        live = pt.surviving_cells(delta)
        remain[delta] = len(live)
        killed[delta] = len(all_c) - len(live)
    assert killed == {2: 11, 3: 15, 4: 14}, killed
    assert remain == {2: 12, 3: 41, 4: 96}, remain
    assert sum(remain.values()) == 149

    # the 12 delta=2 survivors, and every one of them is forced to be a forest
    d2 = pt.surviving_cells(2)
    assert {(c["e"], c["l"], c["s"], c["j"]) for c in d2} == {
        (1, 1, 0, 0), (1, 1, 0, 1), (1, 1, 1, 0), (1, 1, 1, 1), (1, 1, 2, 1),
        (0, 2, 0, 0), (0, 2, 1, 0), (0, 2, 2, 0), (0, 2, 3, 0),
        (0, 2, 4, 0), (0, 2, 5, 0), (0, 2, 6, 0)}
    assert all(c["beta_max"] == 0 for c in d2), [c for c in d2 if c["beta_max"]]

    # beta stratification 105 / 35 / 9, and nothing may carry beta >= 3
    strat = {0: 0, 1: 0, 2: 0}
    for delta in (2, 3, 4):
        for c in pt.surviving_cells(delta):
            assert c["beta_max"] <= 2, c
            strat[c["beta_max"]] += 1
    assert strat == {0: 105, 1: 35, 2: 9}, strat


def test_e0_cells_die_by_kappa_le_M():
    """The 36 e=0 cells: e=0 forces beta=j=x=eta=0, so the whole route is ONE
    exact chain of clean interval macros with gap budget Delta, giving
    kappa <= M(Delta).  MATH.md 8.26.2.

    35 die that way.  The 36th, (0,4,s=6), is an EXACT TIE (kappa=22=M(14)) and
    dies instead by the two eight-class non-lift certificates of 8.20.3 -- this
    test pins that it is exactly one cell, so the day the M-table changes we find
    out rather than silently losing a kill.
    """
    import profile_table as pt

    ties, dead, alive = [], 0, []
    for delta in (2, 3, 4):
        for c in pt.surviving_cells(delta):
            if c["e"] != 0 or c["s"] == 0:
                continue
            kappa = c["v"] - c["s"]
            m = pt.M[c["Delta"]]
            if kappa > m:
                dead += 1
            elif kappa == m:
                ties.append((c["l"], c["s"], c["Delta"], kappa))
            else:
                alive.append(c)
    assert not alive, alive
    assert dead == 35, dead
    assert ties == [(4, 6, 14, 22)], ties       # the (0,4,s=6) tie, and only it
    assert dead + len(ties) == 36


def test_nine_delta2_cells_die_with_margin():
    """The three (1,1) cells: excise <= j anomalous components, cut at the x
    overlength boundaries, so kappa - j <= F_{1+j+x}(Delta).  MATH.md 8.26.2.

    Margins are 9-11, not 0-1: the earlier near-equalities in F2 were an artefact
    of pricing a deficient component as a free phase reset.
    """
    import profile_table as pt

    got = {}
    for c in pt.surviving_cells(2):
        if c["s"] == 0:
            continue
        kappa = 24 - 4 * c["l"] + c["Delta"]          # beta = 0 in every open cell
        if c["e"] == 0:
            cap = pt.M[c["Delta"]]                    # single chain
        else:
            cap = c["j"] + pt.best_sum(1 + c["j"] + c["x"], c["Delta"])
        assert kappa > cap, (c, kappa, cap)           # every one dead
        got[(c["e"], c["l"], c["s"], c["j"])] = kappa - cap

    assert len(got) == 9, sorted(got)
    assert got[(1, 1, 1, 0)] == 10
    assert got[(1, 1, 1, 1)] == 9
    assert got[(1, 1, 2, 1)] == 11
    assert min(got.values()) >= 9


def test_delta3_dies_at_pro_pricing_and_delta4_reduces_to_six_ties():
    """MATH.md 8.27.  delta=3 is soft (margins 3-8); delta=4 is not, and reduces
    to exactly six exact ties, all with j=0."""
    import profile_table as pt

    def kappa(c):
        return 24 - 4 * c["l"] + c["Delta"]

    def survivors(delta, cmul):
        out = []
        for c in pt.surviving_cells(delta):
            if c["s"] == 0 or c["e"] == 0:
                continue
            cap = pt.best_sum(1 + cmul(c["j"]) + c["x"], c["Delta"])
            if cap is not None and kappa(c) <= c["j"] + cap:
                out.append(c)
        return out

    # delta = 3 dies at Pro's own pricing, and the margins are comfortable
    assert survivors(3, lambda j: j) == []
    margins = [kappa(c) - (c["j"] + pt.best_sum(1 + c["j"] + c["x"], c["Delta"]))
               for c in pt.surviving_cells(3) if c["s"] > 0 and c["e"] > 0]
    assert len(margins) == 23
    assert min(margins) >= 3 and max(margins) <= 8

    # delta = 4 does not, even assuming reuse never resets the phase
    ties = survivors(4, lambda j: 0)
    assert {(c["e"], c["l"], c["s"]) for c in ties} == {
        (2, 2, 2), (1, 3, 1), (1, 3, 2), (1, 3, 3), (1, 3, 4), (1, 3, 7)}
    for c in ties:
        assert c["j"] == 0, c
        assert kappa(c) == pt.best_sum(1 + c["x"], c["Delta"]), c    # exact tie


def test_revisit_accounting_distinguishes_runs_from_blocks():
    """eta_rev counts chronological RUNS, not blocks.

    The old code used `sum(t_H - 1)`, charging an internal splice as a revisit and then
    charging its defect again in eta_conn.  It was invisible because every witness we
    hold has eta_rev = 0 -- so this test pins the IDENTITY, which is what actually
    detects a regression, rather than the corpus values, which cannot.
    """
    from components import load_cases, Path
    for name, n, word in load_cases():
        p = Path(word, n)
        assert p.j == p.beta + p.eta_rev + p.J_int, name
        assert p.eta_rev == sum(v - 1 for v in p.r_H.values()), name
        assert p.J_int == sum(p.b_H[c] - p.r_H[c] for c in p.b_H), name
        # runs never exceed blocks, and every component has at least one of each
        for c in p.b_H:
            assert 1 <= p.r_H[c] <= p.b_H[c], (name, c)
