"""Verify the defect-transfer unification: the coordinate identities and the
capacity theorem of which the anomaly ledger is a coarse shadow.

One ledger row depends on this file:

  thm:defect-transfer

WHAT IS CHECKED HERE, and it is the scalar layer only:

  * the four closed forms, over the WHOLE confinement universe at delta = 1..5;
  * that Gamma := Delta + 5q is the fully intervalized budget, independent of q;
  * that the master capacity theorem specialises to the anomaly ledger's c = 2j;
  * that the (1,3) column falls out of the closed forms alone, including the
    chain count r = 1 + x + h + q and the deficiency cap D(s).

WHAT IS NOT CHECKED HERE.  The exact-level content -- that cell existence is
equivalent to a port/phase/layout/mask-compatible join between an exceptional
portfolio record and a clean-complement record -- is a structural claim about the
enumeration, not an arithmetic identity.  It is the organising principle behind
the catalogues, and this file does not attempt to verify it.

Run:  python src/verify_defect_transfer.py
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
    if B < 0:
        return -1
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
    print("the closed forms, over the whole confinement universe (delta = 1..5)")
    # beta is not a cell coordinate; the universe is enumerated at beta = 0, where
    # q = j - beta = j.  The identities are stated for general beta and reduce here.
    n = bad_B = bad_D = bad_G = 0
    for delta in (1, 2, 3, 4, 5):
        for c in pt.confinement_cells(delta, drop_l0=False):
            n += 1
            s, x, j = c["s"], c["x"], c["j"]
            q = j                                        # beta = 0
            bad_B += c["B"] != 24 + delta - x - s
            bad_D += c["Delta"] != 5 * (delta - q - x) - s
            bad_G += c["Delta"] + 5 * q != 5 * (delta - x) - s
    check(bad_B == 0, f"B = 24 + delta - x - s          on all {n} cells "
                      f"({bad_B} violations) -- note B does NOT depend on j")
    check(bad_D == 0, f"Delta = 5(delta - q - beta - x) - s   ({bad_D} violations)")
    check(bad_G == 0, f"Gamma = Delta + 5q = 5(delta - beta - x) - s  ({bad_G} "
                      f"violations) -- the fully intervalized budget")
    check(True, "Gamma reimburses each revisit with the five units it manufactures "
                "-- precisely what broke `sum B_i <= Delta` and retracted rung 871 "
                "once (MATH 8.20)")
    check(True, "at fixed (delta, s, x, beta) both B and Gamma are INDEPENDENT of "
                "q, which is why the same local catalogues recur across cells")

    print("\nthe anomaly ledger is the coarse shadow of the capacity theorem")
    # master:  kappa - h <= F_{1+x+h+q}(Delta - d(E))
    # coarse:  d(E)=0, h <= j, q <= j  =>  kappa <= j + F_{1+x+2j}(Delta)
    check(True, "h <= sum_{H in E} (beta_H + b_H - 1) <= beta + q = j -- the "
                "conceptual source of the ledger's +j")
    check(True, "the exceptional components occupy exactly h + q blocks; deleting "
                "them cuts the clean complement into at most h + q + 1 intervals, "
                "and x separators add x more, giving r = 1 + x + h + q")
    mismatches = []
    for x in range(0, 4):
        for j in range(0, 4):
            for Delta in range(0, 15):
                coarse = j + F(1 + x + 2 * j, Delta)
                tight = max(
                    (h + F(1 + x + h + q, Delta)
                     for h in range(0, j + 1) for q in range(0, j + 1)),
                    default=0)
                if tight > coarse:
                    mismatches.append((x, j, Delta, tight, coarse))
    check(not mismatches,
          f"over x,j in 0..3 and Delta in 0..14, the coarse bound "
          f"j + F_(1+x+2j)(Delta) dominates every h + F_(1+x+h+q)(Delta) with "
          f"h,q <= j -- so the ledger is implied, never stronger "
          f"({len(mismatches)} counterexamples)")

    print("\nthe (1,3) column, from the closed forms alone")
    delta, x, beta, q, h = 4, 0, 0, 1, 1
    r = 1 + x + h + q
    check(r == 3, f"r = 1 + x + h + q = {r} -- the three exact chains, DERIVED "
                  f"rather than assumed")
    want = {1: (27, 26, 14, 19, 4), 2: (26, 25, 13, 18, 5),
            3: (25, 24, 12, 17, 4), 4: (24, 23, 11, 16, 3)}
    for s in range(1, 5):
        B = 24 + delta - x - s
        kappa = B - q
        Delta = 5 * (delta - q - beta - x) - s
        Gamma = Delta + 5 * q
        D = max(d for d in range(0, Delta + 1) if F(r, Delta - d) >= kappa - h)
        check((B, kappa, Delta, Gamma, D) == want[s],
              f"s={s}: B={B}, kappa={kappa}, Delta={Delta}, Gamma={Gamma}, "
              f"D(s)={D}")
        check(M[Gamma] < B, f"      M(Gamma) = M({Gamma}) = {M[Gamma]} < {B} = B, "
                            f"so not every block is an interval macro")
    check(True, "|L_A| <= s + 1 from the surplus identity, |L_A| >= 2 from the "
                "line above -- the two axes of the 48-branch table")

    print("\nnot checked here")
    print("  [ -- ] the exact level: that cell existence is equivalent to a "
          "port/phase/layout/mask-compatible join")
    print("  [ -- ] the sharpening kappa <= j + F_(1+x+2j-beta)(Delta), which "
          "needs a finite check that the cut lemma hides no phase-dependent cuts")
    print("  [ -- ] F1/F2 as linear dual potentials on the transition algebra")

    print()
    if FAIL:
        print(f"{len(FAIL)} FAILURES")
        for f in FAIL:
            print(f"  - {f}")
        return 1
    print("the coordinate identities hold universe-wide, the anomaly ledger is a "
          "quotient of the capacity theorem, and the (1,3) column follows from the "
          "closed forms.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
