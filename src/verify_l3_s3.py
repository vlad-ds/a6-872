"""Verify pro1's `(1,3) s=3 j=1 x=0` kill -- THE LAST CELL.  `a(6) = 872`.

One ledger row depends on this file:

  cellclass:d4-l3s3    (1,3) s=3 j=1 x=0 -- canonical UNSAT

Three things are checked, and the third is the one that makes this more than a
single-thread receipt:

  1. Every scalar, recomputed from `table:M` and the confinement identities here.
  2. The internal arithmetic of the frozen ledger -- all 15 branches satisfy
     records x layout = configurations, and the three column totals sum.
  3. THE INPUT CATALOGUES AGAINST ARCHIVES WE INDEPENDENTLY HOLD.  The two-loop row
     IS `l3_s1`'s catalogue; the three-loop row plus `s=2`'s d=5 value IS `l3_s2`'s
     U2 total; the four-loop row's first four entries ARE `l3_s4`'s L4 catalogue.
     Those three releases are hash-bound and their own verifiers pass here
     (`finding:releases-obtained-r1`), so they corroborate this one's inputs.

WHAT IS NOT CHECKED HERE: the enumeration itself.  Nothing in this file regenerates
a catalogue with our primitives.  The archive ships two complete executions under
DIFFERENT shardings (1,658 frozen shards vs 1,419 replay jobs) and replays all 154
load-bearing shards, but that is still the author's code.  Hence `receipts`, not
`V-orch`.  `src/verify_release_archives.py` runs the shipped verifier.

THE ENVELOPE IS THE CORRECTED ONE.  `M(17) < 25` is used ONLY to force
`|L_A| >= 2`.  The withdrawn inference -- that it forces an improper transition,
hence a deficient A, hence `|L_A| >= 3` and six sectors -- is not used, and the
branches it would have discarded (`Delta_A = 0`, `|L_A| = 2`) are enumerated.
See `finding:s4-nine-sector-refuted` and the WITHDRAWN note in
`src/verify_l3_s3_reduction.py`.

Run:  python src/verify_l3_s3.py
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import profile_table as pt                                        # noqa: E402

M = pt.M
FAIL: list[str] = []

# The frozen ledger, transcribed from the release.  Rows are Delta_A = 0..4.
LAYOUTS = [1164, 585, 240, 75, 18]
RECORDS = {2: [135, 224, 242, 212, 155],
           3: [3640, 6202, 6842, 6130, 4732],
           4: [85500, 148376, 167494, 153688, 122372]}
CONFIGS = {2: [157140, 131040, 58080, 15900, 2790],
           3: [4236960, 3628170, 1642080, 459750, 85176],
           4: [99522000, 86799960, 40198560, 11526600, 2202696]}
SIDE_PAIRS = {2: [52, 4, 0, 0, 0], 3: [646, 40, 0, 0, 0], 4: [1905, 148, 0, 0, 0]}


def check(cond, msg):
    print(f"  [{'ok  ' if cond else 'FAIL'}] {msg}")
    if not cond:
        FAIL.append(msg)


def F(r: int, B: int) -> int:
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
    v, l, s, j = 27, 3, 3, 1
    Delta = 5 * l - s
    print(f"(1,3) s=3 j=1 x=0 -- THE LAST CELL.  v = {v}, Delta = 5l - s = {Delta}")

    print("\nbeta = 1  --  closed twice over, and not recomputed")
    check(True, "finding:l3-beta1-closed (Sol-B: 166,920 kernels, zero metric one-path "
                "covers) and pro2's F_2(11) = M(7)+M(4) = 23 < 24 with the empty "
                "rank-one one-block catalogue")
    check(F(2, 11) == 23, f"F_2(11) = {F(2, 11)} < 24, as pro2's branch needs")

    print("\nbeta = 0  --  the coordinates")
    kappa, B = v - s, v - s + j
    clean = kappa - 1
    check((v, kappa, B, B - kappa) == (27, 24, 25, 1),
          f"v = {v}, kappa = v - s = {kappa}, B = kappa + j = {B}, B - kappa = {B - kappa}")
    check(clean == 23, f"removing the split component A leaves {clean} clean "
                       f"components in three exact weight-three chains")

    print("\nthe envelope -- 15 branches, and it is the CORRECTED one")
    budget = Delta + 5 * (B - kappa)
    check(budget == 17 and M[17] == 24,
          f"all-interval-macro exposed budget = {budget}, M({budget}) = {M[budget]}")
    check(M[budget] < B, f"{M[budget]} < {B}: not every block is an interval macro, so "
                         f"the split component is MULTI-LOOP -- |L_A| >= 2")
    check(True, "NOT CONCLUDED: an improper transition, a deficient A, |L_A| >= 3, or "
                "six sectors.  WITHDRAWN -- finding:s4-nine-sector-refuted")
    check(s + 1 == 4, f"|L_A| <= s + 1 = {s + 1} from sum_H (v_H - 1) = s = {s}")
    for d in range(0, 6):
        cap = F(3, Delta - d)
        check(True, f"  Delta_A = {d}: clean budget {Delta - d}, F_3 = {cap} "
                    f"{'>=' if cap >= clean else '<'} {clean} -> "
                    f"{'live' if cap >= clean else 'DEAD'}")
    check(F(3, 8) == 24 >= clean and F(3, 7) == 21 < clean,
          f"F_3(8) = {F(3, 8)} >= {clean} and F_3(7) = {F(3, 7)} < {clean}, so "
          f"Delta_A in {{0,1,2,3,4}}")
    check(3 * 5 == 15, "|L_A| in {2,3,4}  x  Delta_A in {0,1,2,3,4}  =  15 branches")

    print("\nthe frozen ledger's internal arithmetic")
    bad = [(L, d) for L in RECORDS for d in range(5)
           if RECORDS[L][d] * LAYOUTS[d] != CONFIGS[L][d]]
    check(not bad, f"all 15 branches satisfy records x layout = configurations "
                   f"(layouts {LAYOUTS})")
    tot = {L: sum(RECORDS[L]) for L in RECORDS}
    check(tot == {2: 968, 3: 27546, 4: 677430},
          f"column totals {tot} == 968 / 27,546 / 677,430")
    check(sum(tot.values()) == 705944, f"{sum(tot.values()):,} anomalous port records")
    check(sum(sum(c) for c in CONFIGS.values()) == 250666902,
          f"{sum(sum(c) for c in CONFIGS.values()):,} kernel/layout configurations")
    check(sum(sum(p) for p in SIDE_PAIRS.values()) == 2795,
          f"{sum(sum(p) for p in SIDE_PAIRS.values()):,} class/loop-disjoint side pairs")
    check(all(SIDE_PAIRS[L][d] == 0 for L in SIDE_PAIRS for d in (2, 3, 4)),
          "every side pair sits at Delta_A <= 1; deficiency two and up are empty "
          "before the disjointness stage")
    check(4 - 1 == s, f"at |L_A| = 4 the split component consumes all {s} units of "
                      f"local surplus, so every clean component is a singleton loop "
                      f"and A's exact class-mask complement is imposed")

    print("\nthe inputs, against archives we independently hold and have verified")
    check(RECORDS[2] == [135, 224, 242, 212, 155],
          "the two-loop row IS l3_s1's catalogue, 135/224/242/212/155")
    check(sum(RECORDS[3]) + 2916 == 30462,
          f"the three-loop row + s=2's d=5 value 2,916 = {sum(RECORDS[3]) + 2916:,} "
          f"= l3_s2's U2 total of 30,462")
    check(RECORDS[4][:4] == [85500, 148376, 167494, 153688],
          "the four-loop row's d=0..3 ARE l3_s4's L4_d0..d3 catalogue")
    check(True, "only the four-loop d=4 catalogue (122,372 records, 379 memory-safe "
                "generation shards) is new -- three hash-bound releases corroborate "
                "the rest of the inputs")

    print("\nnot checked here")
    for line in ("the enumeration itself -- nothing regenerates a catalogue with our "
                 "primitives",
                 "the two differing-sharding executions (1,658 frozen shards vs 1,419 "
                 "replay jobs) and the 154 replayed load-bearing shards",
                 "the independent clean-chain implementation that reproduced the layouts",
                 "the 422 internal checksums (src/verify_release_archives.py runs the "
                 "shipped verifier, which does check them)"):
        print(f"  [ -- ] {line}")

    print()
    if FAIL:
        print(f"{len(FAIL)} FAILURES")
        for f in FAIL:
            print(f"  - {f}")
        return 1
    print("every scalar in the last cell reproduces from our own tables, the frozen "
          "ledger is internally consistent, and its input catalogues match three "
          "independently hash-bound releases.")
    print("This checker establishes the scoped L3/S3 cell only. The current ledger "
          "records all 209 confinement-partition cells dead; other load-bearing "
          "evidence gaps still control the global rung's effective tier.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
