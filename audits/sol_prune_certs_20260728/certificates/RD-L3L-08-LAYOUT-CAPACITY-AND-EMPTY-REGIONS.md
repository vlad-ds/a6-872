# PRUNE CERTIFICATE — RD-L3L-08-LAYOUT-CAPACITY-AND-EMPTY-REGIONS

**Verdict:** CERTIFIED  
**Category:** BND / DIRECT  
**Owners/scope:** all four low-s l3 layout generators

## Exact frozen program points

- s1:
  `l3_s1_complete_release.zip::l3_s1_complete_release/l3_s1_search.cpp`,
  `layouts_for:84`, empty list construction `getlist:73`.
- s2:
  `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/l3_s2_obstruction.cpp`,
  `layoutsN:83`, empty queries `getBefore/getAfter/getBetween:80-82`.
- s3:
  `l3_s3_final_release.zip::l3_s3_final_release/src/l3_s3_probe.cpp`,
  `layoutsN:83`, empty queries `80-82`.
- s4:
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/l3_s4_probe.cpp`,
  `layoutsN:83`, empty queries `80-82`.

## Full state and exact predicate/order

The incoming carrier is
`(d_A,D=Delta-d_A,N,ordered regions r0/r1/r2)`. A layout is the full ordered
tuple `((b0,l0),(b1,l1),(b2,l2))`. Loops visit `b0`, then `b1`, then `l0`,
then `l1` in ascending order; `b2=D-b0-b1` and `l2=N-l0-l1` are determined.
Keep exactly when budgets and lengths are nonnegative, sum to `D,N`,
`0<=li<=M[bi]`, and `li==0` iff `bi==0` on an empty region. s2–s4 also
require the exact template vector for each `Spec` to be nonempty; that is a
direct emptiness test, not a capacity surrogate.

For `Spec(0,0)`, before/after return one identity record. Between returns one
identity iff the direct anomaly seam has metric weight exactly three.
Therefore no positional region is forced nonempty.

Downstream reads all six layout integers to select three oriented lists, plus
the anomaly ports used by the empty-middle seam. Enumeration order affects
counters only.

## Four obligations and composition

Every ordered allocation of exact global clean budget and component count is
visited. `M[bi]` is a universal per-region bound; a missing exact template
means no chain carrier exists. The empty identity supplies initialization and
expansion for zero-length outer regions, and the exact direct-seam predicate
does so for the middle. Thus every dropped layout has empty language and PM
holds. Every kept layout expands through all three lists and reaches the join,
preserving acceptance. The independent universe reproduced layout counts
`[1806,972,453,159,33]`, `[1452,769,333,108,24,6]`,
`[1164,585,240,75,18]`, and `[909,438,171,45]`, including live empty fibres.
