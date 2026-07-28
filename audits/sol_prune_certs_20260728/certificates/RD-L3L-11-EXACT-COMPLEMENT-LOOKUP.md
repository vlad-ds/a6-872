# PRUNE CERTIFICATE — RD-L3L-11-EXACT-COMPLEMENT-LOOKUP

**Verdict:** CERTIFIED  
**Category:** INV / DIRECT  
**Owners/scope:** s1 all; s2 U2; s3 L4; s4 W2

## Exact frozen program points and branch switches

| owner | frozen member | exact lines |
|---|---|---|
| s1 | `l3_s1_complete_release.zip::l3_s1_complete_release/l3_s1_search.cpp` | `ALLC:35`, `buildIndex/solve_kernel:87-100`; proof `l3_s1_complete_release.zip::l3_s1_complete_release/L3_S1_COMPLETE_OBSTRUCTION.md:117-134` |
| s2 U2 | `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/l3_s2_obstruction.cpp` | `searchGeneric:90-100`, switch `main:101` (`pre=="U2"`); proof `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/L3_S2_COMPLETE_OBSTRUCTION.md:125-130` |
| s3 L4 | `l3_s3_final_release.zip::l3_s3_final_release/src/l3_s3_probe.cpp` | `searchGeneric:90-100`, switch `main:101` (`pre=="L4"`); proof `l3_s3_final_release.zip::l3_s3_final_release/L3_S3_COMPLETE_OBSTRUCTION.md:121-123` |
| s4 W2 | `l3_s4_complete_release.zip::l3_s4_complete_release/src/l3_s4_probe.cpp` | `searchGeneric:90-100`, switch `main:101` (`pre=="W2"`); proof `l3_s4_complete_release.zip::l3_s4_complete_release/L3_S4_COMPLETE_OBSTRUCTION.md:198-200` |

## Full state and exact predicate/order

The incoming carrier is the complete join state from `RD-L3L-10`. In these
branches the anomaly consumes all local surplus, so all clean components are
singletons and their class union must be exactly
`ALL120 \ anomaly.class_mask`.

After two clean records, form the accumulated class union `cy`; compute
`need=(ALL.a XOR cy.a, ALL.b XOR cy.b)` only after prior disjointness proves
`cy subset ALL`. Keep a third record only from the hash bucket whose complete
class mask equals `need`, then require its complete loop mask disjoint from
the accumulated loop mask. s1 performs the same complement in staged middle
and outer-side order. Buckets retain every distinct loop mask or every record
pointer.

List-side selection follows `RD-L3L-10`; unordered-map order changes only
which valid witness is seen first. No bucket is truncated.

## Four obligations and composition

The anomaly and three exact clean regions initialize a class subset of the
120-class universe. Disjoint union is expansion, and in the scoped
all-surplus branches any valid completion must have the uniquely determined
complement key. A missing key or loop-conflicting bucket member cannot be
repaired, proving PM. Every bucket member is scanned, and the first passing
member is a complete accepted carrier. The strict equality matches the
theorem; relaxed branches are excluded here and enter `RD-L3L-23`.
