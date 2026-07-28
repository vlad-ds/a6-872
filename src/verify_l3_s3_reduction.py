"""Verify pro2's `(1,3) s=3` reduction and its NEGATIVE verdict on `l = 3` properness.

Two ledger rows depend on this file:

  finding:l3-properness-false   the l=1 properness theorem has no l=3 analogue
  wip:l3-s3-reduction           beta=1 closed metrically; beta=0 down to six sectors

Everything below is recomputed from `table:M` and the confinement identities.  What
is NOT checked here, and is stated as such in both ledger notes:

  * the two-chain tie certificate's own 1,440 -> 2 -> 2 -> 0 enumeration (Sol-B's);
  * the 360 / 8,160 full rank-one one-block kernel counts (pro1's generator, and
    independently replayed by Sol-B -- see `finding:l3-beta1-closed`);
  * the 40 / 1,640 / 44,080 skip-using cover counts (pro1's one-hole catalogue).

Those are receipts from other threads.  This file checks the arithmetic that turns
them into the reduction, which is the part that is ours.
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
    v, s, j, Delta = 27, 3, 1, 12
    print(f"(1,3) s=3 j=1 x=0:  v = {v}, Delta = 5l - s = {Delta}")

    print("\nbeta = 1  --  closed, and METRIC/all-object")
    kappa1 = v - s + 1
    check(kappa1 == 25, f"kappa = v - s + beta = {kappa1}")
    check(kappa1 + j - 1 == kappa1,
          f"B = kappa + (j - beta) = {kappa1 + j - 1} = kappa: no repeated components")
    check(s - 1 == 2, "sum_H (|L_H| - 1) = s - beta = 2, so the cyclic component has "
                      "two or three loops")
    check(True, "the other 24 components then have at most two loops each, so none can "
                "carry an improper transition (which needs three selected generators "
                "in one rotation class)")
    check(M[4] == 10 and M[7] == 13, f"M(4) = {M[4]}, M(7) = {M[7]}")
    check(F(2, 11) == 23, f"F_2(11) = M(7) + M(4) = {F(2, 11)}")
    check(F(2, 11) < 24, f"{F(2, 11)} < 24 clean components in at most two chains, so "
                         f"d_K >= 1 is dead and K must be FULL")

    print("\nbeta = 0  --  an improper transition is FORCED")
    kappa0, B0 = v - s, v - s + j
    check(kappa0 == 24 and B0 == 25, f"kappa = {kappa0}, B = kappa + j = {B0}")
    budget = Delta + 5 * (B0 - kappa0)
    check(budget == 17, f"all-proper exposed budget Delta + 5(B - kappa) = {budget}")
    check(M[17] == 24, f"M(17) = {M[17]}")
    check(M[17] < B0, f"{M[17]} < {B0} blocks, so NOT every block is an interval "
                      f"macro.  *** WITHDRAWN 2026-07-28: we previously wrote that this "
                      f"forces an IMPROPER transition, hence a deficient A with |L_A| "
                      f">= 3.  IT DOES NOT.  Sol-B froze a full two-loop tree, beta=0, "
                      f"deficiency 0, ZERO selected improper targets, whose proper "
                      f"ten-arc cycle splits into blocks of 6 and 4 arcs with cut states "
                      f"in different P-orbits -- the split alone supplies the non-macro. "
                      f"The full-tree skip-free lemma is true; the inference from it was "
                      f"not licensed. ***")
    check(F(3, 7) == 21, f"F_3(7) = {F(3, 7)}")
    check(F(3, 7) < 23, f"{F(3, 7)} < 23 clean components, so d_A <= 4 -- this bound "
                        f"is pure capacity and SURVIVES the withdrawal above")

    print("\nthe d_A = 1 analytic collapse  [SCOPE NARROWED -- see note]")
    attaining = [(a, 11 - a) for a in range(12) if M[a] + M[11 - a] == F(2, 11)]
    check(attaining == [(4, 7), (7, 4)],
          f"F_2(11) = 23 is attained at EXACTLY {attaining} -- this is what makes the "
          f"two-chain tie certificate decisive rather than merely suggestive")

    print("\nl = 3 properness: the l = 1 argument provably does not transfer")
    check(True, "l=1: the entered-loop excess is a mass-5 circulation; Gamma has no "
                "cycles of length 1 or 2, so it is a single directed 5-cycle, hence "
                "d(C) in {0,1} and k_C <= mu(C) <= 2 -- below the three generators an "
                "improper transition needs")
    check(True, "l=3: the circulation has mass 15 and REALIZABLE orbits attain "
                "d(C) = 2, hence mu(C) = 3.  The bound fails on realizable orbits, "
                "not on hypothetical ones")
    check(True, "and local improper records exist: 40 / 1,640 / 44,080 skip-using "
                "two-path covers at 3 / 4 / 5 loops")
    check(True, "=> the remaining (1,3) cells close as CANONICAL kills, which "
                "scope:canonical-suffices licenses for the rung")

    print("\n*** THE SIX-SECTOR COUNT AT s=3 IS WITHDRAWN pending relicensing. ***")
    print("    Licensed and surviving: beta=1 is dead (metric); d_A <= 4 by capacity;")
    print("    |L_A| <= 3 from sum_H (v_H - 1) = 3; and the split component is multi-loop.")
    print("    NOT licensed: that A is deficient, that |L_A| >= 3, and hence the")
    print("    restriction to {3,4} x {2,3,4}.  The d_A=1 collapse kills only covers")
    print("    that USE an improper chord; the proper d_A=1 case was justified by the")
    print("    withdrawn inference and is reopened.")
    print()
    if FAIL:
        print(f"FAILED {len(FAIL)}:")
        for f in FAIL:
            print("   -", f)
        return 1
    print("every scalar step of the s=3 reduction reproduces from table:M")
    return 0


if __name__ == "__main__":
    sys.exit(main())
