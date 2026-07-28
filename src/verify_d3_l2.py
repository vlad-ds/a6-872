"""Replay of `cellclass:d3-l2`: the three delta = 3 cells at (e,l) = (1,2), j = 1,
x = 0, beta = 0, namely s = 1, 2 and 4.

Every one has ONE component A in two chronological blocks and every other component in
one, so the reduced word is

        C0  A1  C1  A2  C2

with all four displayed boundaries of exact metric weight 3.  We normalize A1's physical
start to 123456.  Then kappa - 1 clean one-block components have to fit into the three
chains C0, C1, C2, whose exposed deficiencies sum to Delta - Delta_A.

  s = 1  Delta = 9,  kappa = 25.  Total local surplus is 1, so no class carries three
         selected cuts and (thm:s1-proper) every weight-2 transition is proper; hence
         every one-block component is an exact interval macro in the UNRESTRICTED
         metric model and this cell needs no canonicalization.  F_3(7) = 21 < 24 forces
         Delta_A in {0,1}; F_2(9) = 20 < 24 forces all three chains nonempty.  We then
         enumerate every normalized two-block kernel for A and every maximizing budget
         split, and count the admissible C0 chains.  Zero, in all four families.
  s = 4  Delta = 6,  kappa = 22.  F_3(5) = 18 < 21 forces A full.  A full two-block
         component has cut states z1, z2 with blocks tau2(z1) -> z2 and tau2(z2) -> z1.
         We normalize tau2(z1) = 123456, allow ALL 720 values of z2, and discard A's
         support entirely -- a relaxation, so a zero is sound.  Zero middle chains.
  s = 2  Delta = 8,  kappa = 24.  F_3(7) = 21 < 23 forces A full.  F_3(8) = 24 means a
         23-component completion has exactly one chain one below its M maximum.  Same
         relaxation; zero residuals.

INDEPENDENCE.  Everything is computed by src/d3_cert_lib, which is written from the
statements against src/components.py.  Pro's pipeline is neither imported nor read.
The two-block kernels are found by our own linear-forest enumerator using the METRIC
successor relation (both tau2(u) and shift^2(u)), which is a superset of the proper-only
relation, so our kernel catalogues can only be larger than the truth requires.

Run:  python src/verify_d3_l2.py            (about 2 minutes)
"""

from __future__ import annotations

import pathlib
import sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import d3_cert_lib as L                                            # noqa: E402

FAIL = []
ID6 = L.ID6


def check(cond, msg):
    print(f"  [{'ok  ' if cond else 'FAIL'}] {msg}")
    if not cond:
        FAIL.append(msg)


def tau2_inv(q):
    return (q[5], q[4], q[0], q[1], q[2], q[3])


def instances(templates):
    """Every S_6 image of a list of chain templates, as chain records."""
    out = []
    for t in templates:
        for a in L.PERMS:
            out.append(L.chain_record(L.transform_chain(t, a)))
    return out


def main():
    print("Re-deriving M(B) and the maximizing-chain templates")
    M = L.m_table(9)
    print("  " + "  ".join(f"M({b})={M[b]}" for b in sorted(M)))
    maxt = {b: L.chains_from_root(b, M[b], M) for b in range(10)}
    got = {b: len(v) for b, v in maxt.items()}
    check(got == {0: 1, 1: 2, 2: 1, 3: 3, 4: 1, 5: 4, 6: 4, 7: 2, 8: 2, 9: 20},
          f"normalized maximizing-chain counts by budget: {got}")
    neart = {b: L.chains_from_root(b, M[b] - 1, M) for b in (0, 2, 4)}
    check({b: len(v) for b, v in neart.items()} == {0: 1, 2: 2, 4: 2},
          f"near-maximal (length M(B)-1) counts: {{b: len for b in 0,2,4}} = "
          f"{ {b: len(v) for b, v in neart.items()} }")

    F = lambda r, B: L.best_sum(M, r, B)                            # noqa: E731
    check((F(3, 7), F(2, 9), F(3, 5), F(3, 6), F(3, 8), F(3, 9)) ==
          (21, 20, 18, 21, 24, 24),
          f"F_3(7)={F(3,7)} F_2(9)={F(2,9)} F_3(5)={F(3,5)} F_3(6)={F(3,6)} "
          f"F_3(8)={F(3,8)} F_3(9)={F(3,9)}")

    maxi = {b: instances(maxt[b]) for b in range(10)}
    neari = {b: instances(neart[b]) for b in (0, 2, 4)}

    # ------------------------------------------------------------------ s = 1
    print("\ns = 1  (Delta = 9, kappa = 25)  -- metric / all-object")
    check(F(3, 7) < 24, "F_3(7) = 21 < 24 forces Delta_A in {0,1}")
    check(F(2, 9) < 24, "F_2(9) = 20 < 24 forces all three clean chains nonempty")

    fams = {}
    fams[("singleton", 0)] = L.singleton_kernels(2, 0, proper_only=False)
    fams[("singleton", 1)] = L.singleton_kernels(2, 1, proper_only=False)
    fams[("two-loop", 0)] = L.two_loop_kernels(2, 0, proper_only=False)
    fams[("two-loop", 1)] = L.two_loop_kernels(2, 1, proper_only=False)
    sizes = {k: len(v) for k, v in fams.items()}
    check(sizes == {("singleton", 0): 4, ("singleton", 1): 6,
                    ("two-loop", 0): 135, ("two-loop", 1): 224},
          f"normalized two-block kernel catalogue {sizes} "
          f"(recorded 4 / 6 and 135 / 224)")

    # the properness theorem is not needed for the catalogue: check it anyway
    same = all(L.singleton_kernels(2, d, proper_only=True) == fams[("singleton", d)]
               for d in (0, 1))
    check(same, "proper-only and metric successor relations give the SAME singleton "
                "kernels -- an improper step needs a class with three selected cuts")

    splits = {dA: L.maximizing_splits(M, 9 - dA, 24) for dA in (0, 1)}
    check({d: len(v) for d, v in splits.items()} == {0: 24, 1: 6},
          f"maximizing budget splits: {{0: 24, 1: 6}} == "
          f"{ {d: len(v) for d, v in splits.items()} }")

    # C0 must exit at weight 3 into A1's normalized start 123456
    port = {b: [r for r in maxi[b] if L.W(r["exit"], ID6) == 3] for b in range(10)}
    print(f"    maximizing chains porting into 123456, by budget: "
          f"{ {b: len(port[b]) for b in range(10)} }")

    rows = []
    for (kind, dA), ks in sorted(fams.items()):
        tested = cands = 0
        for ports, cmask, lmask in ks:
            for b0, b1, b2 in splits[dA]:
                tested += 1
                cands += sum(1 for r in port[b0]
                             if not (r["union"] & cmask or r["loopset"] & lmask))
        rows.append((kind, dA, len(ks), tested, cands))
        print(f"    {kind:>9} Delta_A={dA}: {len(ks):>3} kernels x "
              f"{len(splits[dA]):>2} splits = {tested:>4} kernel-splits, "
              f"{cands} C0 candidates")
    check(all(r[4] == 0 for r in rows),
          "ZERO admissible C0 chains in all four kernel families")
    check(sorted((r[3]) for r in rows) == [36, 96, 1344, 3240],
          f"kernel-split totals {sorted(r[3] for r in rows)} "
          f"(recorded 96 / 36 / 3240 / 1344)")

    # why the zero is total: the supports have to partition all 120 classes exactly
    for dA in (0, 1):
        b = splits[dA][0]
        used = sum(5 * M[x] - x for x in b)
        print(f"    (Delta_A={dA}: clean supports use {used} of the 120 rotation "
              f"classes, A uses {9 - dA}, total {used + 9 - dA})")

    # ------------------------------------------------------------------ s = 4
    print("\ns = 4  (Delta = 6, kappa = 22)  -- canonical, support-relaxed")
    check(F(3, 5) < 21, "F_3(5) = 18 < 21 forces A full (Delta_A = 0)")
    sp4 = L.maximizing_splits(M, 6, 21)
    check(len(sp4) == 7, f"{len(sp4)} maximizing budget splits at Delta = 6 (expect 7)")
    st4 = Counter()
    for z2 in L.PERMS:
        a2 = L.tau2(z2)
        for b0, b1, b2 in sp4:
            st4["configs"] += 1
            st4["middle"] += sum(1 for r in maxi[b1]
                                 if L.W(z2, r["start"]) == 3
                                 and L.W(r["exit"], a2) == 3)
    check(st4["configs"] == 5040,
          f"{st4['configs']} relaxed configurations (720 z2 x 7 splits; recorded 5040)")
    check(st4["middle"] == 0,
          f"{st4['middle']} middle chains satisfy z2 -> C1 -> tau2(z2) (recorded 0)")

    # ------------------------------------------------------------------ s = 2
    print("\ns = 2  (Delta = 8, kappa = 24)  -- canonical, support-relaxed")
    check(F(3, 7) < 23, "F_3(7) = 21 < 23 forces A full (Delta_A = 0)")
    check(F(3, 8) == 24, "F_3(8) = 24, so exactly one chain is one below its maximum")
    sp2 = L.maximizing_splits(M, 8, 24)
    check(sorted(sp2) == sorted(set(sp2)) and len(sp2) == 6,
          f"{len(sp2)} maximizing budget splits at Delta = 8 (expect 6: the "
          f"permutations of (0,4,4) and (2,2,4))")
    z1 = tau2_inv(ID6)
    check(L.tau2(z1) == ID6, f"z1 = {''.join(map(str, z1))} has tau2(z1) = 123456")

    st2 = Counter()
    for z2 in L.PERMS:
        a2 = L.tau2(z2)
        for b0, b1, b2 in sp2:
            for slot in range(3):
                cat = [neari[b0] if slot == 0 else maxi[b0],
                       neari[b1] if slot == 1 else maxi[b1],
                       neari[b2] if slot == 2 else maxi[b2]]
                st2["configs"] += 1
                L1 = [r for r in cat[1] if L.W(z2, r["start"]) == 3
                      and L.W(r["exit"], a2) == 3]
                st2["middle"] += len(L1)
                if not L1:
                    continue
                L0 = [r for r in cat[0] if L.W(r["exit"], ID6) == 3]
                L2 = [r for r in cat[2] if L.W(z1, r["start"]) == 3]
                for r0 in L0:
                    for r1 in L1:
                        if r0["union"] & r1["union"] or r0["loopset"] & r1["loopset"]:
                            continue
                        st2["pair01"] += 1
                        u = r0["union"] | r1["union"]
                        lm = r0["loopset"] | r1["loopset"]
                        for r2 in L2:
                            if u & r2["union"] or lm & r2["loopset"]:
                                continue
                            st2["residual"] += 1
    check(st2["configs"] == 12960,
          f"{st2['configs']} relaxed configurations (720 x 6 x 3; recorded 12960)")
    check(st2["middle"] == 1440,
          f"{st2['middle']} middle chains meeting both A ports (recorded 1440)")
    check(st2["pair01"] == 1200,
          f"{st2['pair01']} class- and loop-disjoint (C0,C1) pairs (recorded 1200)")
    check(st2["residual"] == 0,
          f"{st2['residual']} pairs admit a disjoint C2 (recorded 0)")

    print()
    if FAIL:
        print(f"FAILED {len(FAIL)}:")
        for f in FAIL:
            print("   -", f)
        return 1
    print("cellclass:d3-l2 replayed from our own primitives: all three cells UNSAT")
    print("(s=1 metric/all-object, s=2 and s=4 canonical with A relaxed).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
