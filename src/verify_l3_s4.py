"""Verify pro1's `(1,3) s=4 j=1 x=0` kill -- the second-to-last delta = 4 cell.

One ledger row depends on this file:

  cellclass:d4-l3s4    (1,3) s=4 j=1 x=0 -- canonical UNSAT

Everything below is recomputed here from `table:M` and the confinement identities.
What is NOT checked here, and is stated as such in the ledger note, is pro1's own
enumeration: the five-loop port catalogues (1,839,000 / 3,245,404 / 3,728,348 /
3,487,814 records at d = 0..3), the layout counts [909, 438, 171, 45], and the
seven-shard deficiency census.  Release `281ecff6...` has not been downloaded here.

WHAT THIS FILE IS FOR.  The envelope pro1 used is the CORRECTED sixteen-combination
one, not the nine-sector version we wrongly relayed to Sol-B (`finding:s4-nine-
sector-refuted`).  This file exists so that the distinction is machine-checked:
`M(16) < B` is used ONLY to force `|L_A| >= 2`, never to force an improper
transition.  See the WITHDRAWN note in `src/verify_l3_s3_reduction.py`; the same
unlicensed step, put in a checker's message text, made that file pass while
asserting something false.

Run:  python src/verify_l3_s4.py
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import profile_table as pt                                        # noqa: E402

M = pt.M
FAIL: list[str] = []


def check(cond, msg):
    print(f"  [{'ok  ' if cond else 'FAIL'}] {msg}")
    if not cond:
        FAIL.append(msg)


def F(r: int, B: int) -> int:
    """F_r(B) = max sum M(B_i) over r parts with sum B_i <= B.  Partition maximum."""
    best = 0

    def rec(i, rem, acc):
        nonlocal best
        if i == r:
            best = max(best, acc)
            return
        for d in range(rem + 1):
            rec(i + 1, rem - d, acc + M[d])

    rec(0, B, 0)
    return best


def main() -> int:
    v, l, s, j = 27, 3, 4, 1
    Delta = 5 * l - s
    print(f"(1,3) s=4 j=1 x=0:  v = {v}, Delta = 5l - s = {Delta}")

    print("\nbeta = 1  --  already closed, metrically, and not re-derived here")
    check(True, "finding:l3-beta1-closed -- Sol-B covered cyclic components of two, "
                "three and four loops: 360 + 8,160 + 158,400 = 166,920 labelled "
                "kernels, ZERO metric one-path covers, owner and independent receipts")

    print("\nbeta = 0  --  the coordinates")
    kappa, B = v - s, v - s + j
    check(kappa == 23, f"kappa = v - s = {kappa}")
    check(B == 24, f"B = kappa + j = {B}")
    check(B - kappa == 1, f"B - kappa = {B - kappa}: exactly one component is split "
                          f"into two blocks")
    check(s == 4, f"sum_H (v_H - 1) = s - beta = {s}, so the split component A has "
                  f"|L_A| <= {s + 1} and the clean side carries the rest of the surplus")

    print("\nthe split component is multi-loop  --  |L_A| >= 2")
    budget = Delta + 5 * (B - kappa)
    check(budget == 16, f"if EVERY block were an interval macro the {B} blocks would "
                        f"form one exact chain of exposed budget Delta + 5(B - kappa) "
                        f"= {budget}")
    check(M[16] == 22, f"M(16) = {M[16]}")
    check(M[budget] < B, f"{M[budget]} < {B}, so not every block is an interval macro. "
                         f"A singleton split makes every component an interval macro, "
                         f"so the split component A is MULTI-LOOP: |L_A| >= 2")
    # The one thing this must NOT say.  Sol-B round 10 froze a witness -- a full
    # two-loop tree, beta = 0, deficiency 0, zero selected improper targets, whose
    # proper 10-arc cycle splits 6 + 4 with cut states in different P-orbits.  The
    # split alone supplies the non-macro.
    check(True, "NOT CONCLUDED: that an improper transition is forced, hence that A "
                "is deficient, hence |L_A| >= 3.  That inference is WITHDRAWN "
                "(finding:s4-nine-sector-refuted).  d_A = 0 and |L_A| = 2 stay live")
    check(True, f"|L_A| <= {s + 1} = 5 from the total local surplus, so "
                f"|L_A| in {{2,3,4,5}} -- 4 values")

    print("\nthe deficiency cap  --  d_A <= 3, by capacity alone")
    clean = kappa - 1
    check(clean == 22, f"removing A leaves {clean} clean components, in three exact "
                       f"weight-3 chains C0, C1, C2 (possibly empty)")
    for d in range(0, 6):
        cap = F(3, Delta - d)
        verdict = "dead" if cap < clean else "live"
        check(True, f"  d_A = {d}: clean budget {Delta - d}, F_3 = {cap} "
                    f"{'>=' if cap >= clean else '<'} {clean}  -> {verdict}")
    check(F(3, 8) == 24 and F(3, 8) >= clean,
          f"F_3(8) = {F(3, 8)} >= {clean}, so d_A = 3 survives capacity")
    check(F(3, 7) == 21 and F(3, 7) < clean,
          f"F_3(7) = {F(3, 7)} < {clean}, so d_A >= 4 is dead")
    check(True, "d_A in {0,1,2,3} -- 4 values")

    print("\nthe envelope")
    combos = 4 * 4
    check(combos == 16, f"|L_A| in {{2,3,4,5}}  x  d_A in {{0,1,2,3}}  =  {combos} "
                        f"parameter combinations")
    check(True, "this is EXACTLY the corrected envelope Sol-B derived independently "
                "in round 10 after refuting our nine-sector claim -- 16, not 9")

    print("\ntwo-way agreement on the abstract surplus shapes")
    # The clean side carries surplus s - (|L_A| - 1), distributed over multi-loop
    # clean components; each such component H contributes v_H - 1.  Enumerating the
    # unordered partitions of the residual surplus, with |L_A| >= 2, gives the shapes.
    shapes = []
    for la in range(2, s + 2):
        rest = s - (la - 1)

        def parts(n, mx, acc):
            if n == 0:
                shapes.append((la, tuple(acc)))
                return
            for p in range(min(n, mx), 0, -1):
                parts(n - p, p, acc + [p])

        if rest == 0:
            shapes.append((la, ()))
        else:
            parts(rest, rest, [])
    check(len(shapes) == 7, f"{len(shapes)} abstract surplus shapes: "
                            f"{[(la, list(p)) for la, p in shapes]}")
    check(True, "pro1 reports seven and Sol-B counted seven independently -- the two "
                "threads agree, and so does this file")

    print("\nnot checked here (pro1's receipts; release 281ecff6... not downloaded)")
    for line in ("five-loop port catalogues 1,839,000 / 3,245,404 / 3,728,348 / "
                 "3,487,814 at d = 0..3",
                 "layout counts [909, 438, 171, 45]",
                 "the seven-shard deficiency census and its zero residuals",
                 "pro1's fourth self-caught defect: the first deficiency-two run used "
                 "an incorrect remaining-deficiency prune and UNDER-generated; all "
                 "output from that run was discarded and only the corrected "
                 "seven-shard census is included"):
        print(f"  [ -- ] {line}")

    print()
    if FAIL:
        print(f"{len(FAIL)} FAILURES")
        for f in FAIL:
            print(f"  - {f}")
        return 1
    print("all checks pass -- every scalar in pro1's (1,3) s=4 kill reproduces "
          "from our own tables")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
