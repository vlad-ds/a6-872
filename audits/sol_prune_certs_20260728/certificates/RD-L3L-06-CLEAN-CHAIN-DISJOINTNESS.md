# PRUNE CERTIFICATE — RD-L3L-06-CLEAN-CHAIN-DISJOINTNESS

**Verdict:** CERTIFIED  
**Category:** INV / DIRECT  
**Owners/scope:** all four low-s l3 clean-chain generators

## Exact frozen program points

- s1:
  `l3_s1_complete_release.zip::l3_s1_complete_release/l3_s1_search.cpp`,
  `dfs_chain:64-67`.
- s2:
  `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/l3_s2_obstruction.cpp`,
  `getTemplates/rec:70-74`.
- s3:
  `l3_s3_final_release.zip::l3_s3_final_release/src/l3_s3_probe.cpp`,
  `getTemplates/rec:70-74`.
- s4:
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/l3_s4_probe.cpp`,
  `getTemplates/rec:70-74`.

## Full state, exact predicate, and order

The incoming recursion carrier is the full tuple declared in `RD-L3L-05`,
including the ordered macro path, current endpoint, budget, complete
120-class mask, and complete 144-loop mask. For a candidate macro `m`, form
its one-bit boundary-loop mask `lb`. Keep exactly when
`(class_mask & m.class_mask)==0` and `(loop_mask & lb)==0`, in addition to
the resource predicate; otherwise skip it. s1 spells these as
`any_and(cm,m.cm)` and `any_and(lm,bit)`, while s2–s4 use
`!disj(cm,m.cm)` and `!disj(lm,lb)`.

Candidates are visited in adjacency-vector order. No equal-score or first
representative is kept: every passing candidate recurses. Downstream reads
the final start/exit and both accumulated masks; no omitted overlapping
history is read.

## Four obligations and composition

The first macro initializes masks to its exact supports. Expansion unions a
candidate only after both intersections are empty, so every live/post-dedup
carrier represents pairwise-disjoint clean components. A repeated rotation
class or boundary loop cannot be repaired by adding later components; every
completion remains invalid, proving PM for each skip. At exact depth/budget,
the emitted masks are the union used by the anomaly join and therefore
preserve acceptance. This invariant composes after the resource bound and is
preserved by full-record equality dedup, orientation (a bijection), and later
pairwise join checks.
