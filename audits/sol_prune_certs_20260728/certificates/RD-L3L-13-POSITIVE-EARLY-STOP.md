# PRUNE CERTIFICATE — RD-L3L-13-POSITIVE-EARLY-STOP

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Owners/scope:** all four low-s l3 consumers

## Exact frozen program points

| owner | frozen member | success return and caller |
|---|---|---|
| s1 | `l3_s1_complete_release.zip::l3_s1_complete_release/l3_s1_search.cpp` | complete-hit return `solve_kernel:91-100`; caller/exit `main:102-104` |
| s2 | `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/l3_s2_obstruction.cpp` | `searchGeneric:90-100`; `stopFirst=true` and exit `main:101` |
| s3 | `l3_s3_final_release.zip::l3_s3_final_release/src/l3_s3_probe.cpp` | `searchGeneric:90-100`; `main:101` |
| s4 | `l3_s4_complete_release.zip::l3_s4_complete_release/src/l3_s4_probe.cpp` | `searchGeneric:90-100`; `main:101` |

## Complete incoming state and exact predicate/order

The incoming terminal carrier is
`(branch,prefix,d,kernel index/range,anomaly ports and complete masks,
ordered layout, three oriented records with start/exit and complete masks,
accumulated class/loop masks,exactComplement,stopFirst,statistics)`.
The success return is reached only after all boundary queries, anomaly/list
conflicts, pairwise class/loop conflicts, and either exact complement plus
loop disjointness or the relaxed third-record disjointness have passed.

s1 returns `true` and then process status 2. s2–s4 increment `res`, return the
current `SStat` iff `stopFirst`, and `main` returns status 2 when `res>0`.
Nested loop/hash order selects which accepted witness is reported; it cannot
change existential positivity. Statistics are diagnostic future reads only.

## Four obligations and composition

All partial carriers are initialized and expanded before the stop. At this
site the carrier is already complete and satisfies the exact branch
acceptance predicate, so discarding unvisited later candidates preserves the
existential answer and PM. The returned positive status is acceptance
itself. There is no early-zero path: a zero status is produced only after the
kernel range, every layout, and every candidate loop exhausts. Shard drivers
verify contiguous full ranges before aggregating zero, so local positive
stops cannot be mistaken for a complete zero.
