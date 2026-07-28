# PRUNE CERTIFICATE — RD-L3L-02-ANOMALY-DEFICIENCY-CAPACITY

**Verdict:** CERTIFIED  
**Category:** BND — declared proof reduction  
**Owners/scope:** low-s l3 s1–s4, canonical scope

## Exact frozen identity

| owner | frozen proof member and lines | exact production driver/consumer |
|---|---|---|
| s1 | `l3_s1_complete_release.zip::l3_s1_complete_release/L3_S1_COMPLETE_OBSTRUCTION.md:57-65` | `l3_s1_complete_release.zip::l3_s1_complete_release/verify_release.py:22-24,39-44,58-80`; consumer `l3_s1_complete_release.zip::l3_s1_complete_release/l3_s1_search.cpp:83-84,102-103` |
| s2 | `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/L3_S2_COMPLETE_OBSTRUCTION.md:100-112,147-158` | `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/run_all.sh:8-23`; consumer `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/l3_s2_obstruction.cpp:90-101` |
| s3 | `l3_s3_final_release.zip::l3_s3_final_release/L3_S3_COMPLETE_OBSTRUCTION.md:47-60` | `l3_s3_final_release.zip::l3_s3_final_release/run_all.py:39-43,50-64`; consumer `l3_s3_final_release.zip::l3_s3_final_release/src/l3_s3_probe.cpp:90-101` |
| s4 | `l3_s4_complete_release.zip::l3_s4_complete_release/L3_S4_COMPLETE_OBSTRUCTION.md:56-70` | `l3_s4_complete_release.zip::l3_s4_complete_release/run_all.py:28-40,46-55`; consumer `l3_s4_complete_release.zip::l3_s4_complete_release/src/l3_s4_probe.cpp:90-101` |

## Exact keep/drop predicate

Let `d_A` be the exact deficiency of the split anomaly and let the `N` clean
components occupy three exact chains with budget `Delta-d_A`. The proof drops
and the frozen drivers omit exactly:

| s | `N` | keep | drop | universal contradiction |
|---:|---:|---|---|---|
| 1 | 25 | `0<=d_A<=4` | `d_A>=5` | clean budget `<=9`, `F_3(9)=24<25` |
| 2 | 24 | `0<=d_A<=5` | `d_A>=6` | clean budget `<=7`, `F_3(7)=21<24` |
| 3 | 23 | `0<=d_A<=4` | `d_A>=5` | clean budget `<=7`, `F_3(7)=21<23` |
| 4 | 22 | `0<=d_A<=3` | `d_A>=4` | clean budget `<=7`, `F_3(7)=21<22` |

There is no tie-break. Drivers visit the retained integer deficiencies in
ascending order (s1's consumer searches them in descending order internally);
order changes only the log/witness order.

## Complete incoming state and future reads

The incoming carrier is the full state from `RD-L3L-01` plus the selected
incidence set of `A`, exact `d_A=5|L_A|-|E_A|`, the ordered three clean
regions, their component identities, and their remaining exact deficiency
budget. Deficiency is additive across disjoint components and no expansion
can refund already assigned deficiency.

Downstream reads are exactly `d_A`, anomaly prefix/loop count, normalized
ports, complete anomaly masks, `N`, and the layout budget `Delta-d_A`.
Neither the probes nor catalogue generators read a finer history of how the
discarded excessive deficiency arose.

## Four obligations and composition

Every initialized route has a unique integer `d_A`. Component expansion
preserves the additive deficiency identity. For every completion of a
dropped carrier, the remaining three clean chains contain at most `F_3` of
the displayed budget, strictly fewer than `N`; hence no accepted route is
possible and PM holds. The non-strict kept endpoint and strict dropped
endpoint exactly match the theorem. Every retained `d_A` is present in the
driver ranges and reaches the exact consumer, so acceptance is preserved.
This bound composes after singleton exclusion and before layout enumeration;
the independent DP receipt checked 462 inclusive resource triples with zero
differences.
