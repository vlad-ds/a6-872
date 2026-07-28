# PRUNE CERTIFICATE — RD-L3L-09-ORIENTED-LIST-CACHES

**Verdict:** CERTIFIED  
**Category:** SUB  
**Owners/scope:** all four low-s consumers under frozen production call order

## Exact frozen program points

| owner | frozen member | functions/lines | call site |
|---|---|---|---|
| s1 | `l3_s1_complete_release.zip::l3_s1_complete_release/l3_s1_search.cpp` | `CacheKey`, `getlist`: `70-81` | `solve_kernel:91-96` |
| s2 | `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/l3_s2_obstruction.cpp` | `transform`, `dedup`, three caches/queries: `75-82` | `searchGeneric:90-95` |
| s3 | `l3_s3_final_release.zip::l3_s3_final_release/src/l3_s3_probe.cpp` | `transform`, `dedup`, caches/queries: `75-82` | `searchGeneric:90-95` |
| s4 | `l3_s4_complete_release.zip::l3_s4_complete_release/src/l3_s4_probe.cpp` | `transform`, `dedup`, caches/queries: `75-82` | `searchGeneric:90-95` |

## Full incoming state, keys, and future reads

The carrier is
`(role,Spec B,L,source,target,template start,template exit,
template class_mask,template loop_mask,immutable relabel/weight tables)`.
The returned full record is `(start,exit,class_mask,loop_mask)`; all four
fields are later read by boundary formation and support filters.

s1 keys exactly `(role,B,L,p1,p2)`. s2–s4 keys are:
`before=(B,L)`, `after=(B,L,source)`, and
`between=(B,L,source,target)`. The before function has a formal target not in
its key, but every frozen call at `searchGeneric:91-92` passes the single
normalized `A=123456`; this certificate is restricted to that production
invariant.

## Exact predicate, tie/order, and composition

On a miss, enumerate every relabeling satisfying the requested boundary,
then sort/unique by all seven storage words
`(start,exit,cm.a,cm.b,lm.a,lm.b,lm.c)`; on a hit, substitute the stored
vector. The lexicographically first equal record is retained. Empty sentinels
are inserted before endpoint dereference and are key-determined.

For a complete key, recomputation is a pure function of immutable tables.
Equal records have identical later boundary and support behavior, so every
dropped duplicate has a final-kept same-site dominator and cache substitution
preserves PM. Initialization comes from the complete template list;
orientation is a bijective global relabeling, giving expansion closure; joins
scan the whole cached vector, preserving acceptance. A future non-`A` before
call would require adding target to that cache key and is outside scope.
