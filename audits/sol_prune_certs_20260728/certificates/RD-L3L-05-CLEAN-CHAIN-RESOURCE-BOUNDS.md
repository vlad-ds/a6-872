# PRUNE CERTIFICATE — RD-L3L-05-CLEAN-CHAIN-RESOURCE-BOUNDS

**Verdict:** CERTIFIED  
**Category:** BND / DIRECT  
**Owners/scope:** all four low-s l3 clean-chain generators

## Exact frozen program points

| owner | frozen archive member | function and lines |
|---|---|---|
| s1 | `l3_s1_complete_release.zip::l3_s1_complete_release/l3_s1_search.cpp` | `dfs_chain`, `build_spec`: `64-67` |
| s2 | `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/l3_s2_obstruction.cpp` | `getTemplates` and nested `rec`: `70-74` |
| s3 | `l3_s3_final_release.zip::l3_s3_final_release/src/l3_s3_probe.cpp` | `getTemplates` and nested `rec`: `70-74` |
| s4 | `l3_s4_complete_release.zip::l3_s4_complete_release/src/l3_s4_probe.cpp` | `getTemplates` and nested `rec`: `70-74` |

## Full incoming carrier and downstream reads

At a recursion program point the complete carrier is
`(Spec B,L, path[0..n), current macro idx, accumulated budget bud,
class_mask, loop_mask, immutable macro/adjacency tables)`. Each macro contains
`(start,exit,q,loop,class_mask)`. The downstream record contains exactly
`(start,exit,class_mask,loop_mask)` (s1's normalized start is the immutable
`ROOT_START` and only `exit` is stored before orientation). Later code reads
all four fields, plus the original `Spec` through the cache key; it does not
read construction history.

## Exact keep/drop predicate and order

At `n==L`, emit iff `bud==B`. Before expansion, drop if `bud>B` or if
`n+M[B-bud]<L`; for each child, skip when `bud+macro.q>B`. The s2–s4 compact
spelling is `rem<0 || n+MV[rem]<sp.L` and `bud+m.q>sp.B`; s1 uses the same
strict comparisons. Seeds visit `q=0..4` and children follow frozen adjacency
vector order. There is no score or tie survivor.

The bound is universal: `M[r]` is the exact maximum number of further
interval macros possible with remaining nonrefundable budget `r`. Equality
is retained. A state with `n+M[r]<L` cannot reach length `L`; every emitted
state has exact length and budget.

## Four obligations and composition

The root macro initializes every normalized first macro and every allowed
initial `q`. Every legal exact-weight-three continuation is present in the
adjacency table, and the non-strict capacity frontier retains every possible
completion. Rejected carriers have empty downstream language, establishing
PM. Exact terminal equality creates the full record consumed by orientation
and join, establishing acceptance. This site runs after layout supplies
`(B,L)` and before exact-record dedup; later dedup preserves every field read
here.
