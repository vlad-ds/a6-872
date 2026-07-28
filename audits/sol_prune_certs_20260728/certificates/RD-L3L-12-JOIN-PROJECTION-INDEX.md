# PRUNE CERTIFICATE — RD-L3L-12-JOIN-PROJECTION-INDEX

**Verdict:** CERTIFIED  
**Category:** SUB / DIRECT  
**Owners/scope:** exact-complement joins in s1–s4

## Exact frozen program points

- s1:
  `l3_s1_complete_release.zip::l3_s1_complete_release/l3_s1_search.cpp`,
  `buildIndex:87-88`, use `solve_kernel:91-96`.
- s2:
  `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/l3_s2_obstruction.cpp`,
  index construction/use `searchGeneric:93-94`, branch switch `main:101`.
- s3:
  `l3_s3_final_release.zip::l3_s3_final_release/src/l3_s3_probe.cpp`,
  `searchGeneric:93-94`, `main:101`.
- s4:
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/l3_s4_probe.cpp`,
  `searchGeneric:93-94`, `main:101`.

## Full state, projection, predicate, and tie

Before indexing a record is
`(region,start,exit,class_mask[120],loop_mask[144])`, alongside fixed anomaly
masks, oriented-list boundary arguments, layout, and accumulated masks.
Start/exit have already been consumed by `getBefore/getBetween/getAfter`.
The only future reads at this site are complete class mask for complement
lookup and complete loop mask for disjointness.

s1 first rejects anomaly-conflicting masks, groups by the complete class mask,
and sort/uniques only equal complete loop masks, retaining the lexicographic
first equal value. s2–s4 group pointers by complete class mask and retain
every pointer; earlier full-record dedup has already removed only equality.
Hash and list order are nonsemantic.

## Four obligations and composition

Every oriented boundary-compatible record enters the pre-index frontier.
Because endpoints are fixed/consumed, two records with equal remaining masks
have equal successors under every complement and loop test. The final-kept
same-site mask is therefore a mutual SUB dominator; grouping unequal loop
masks in one class bucket drops none. Every needed bucket is fully scanned,
preserving expansion and acceptance. This projection composes only after
`RD-L3L-09/10`; moving it before orientation would be outside the
certificate.
