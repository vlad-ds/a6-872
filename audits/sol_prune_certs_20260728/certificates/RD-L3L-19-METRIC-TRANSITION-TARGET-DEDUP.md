# PRUNE CERTIFICATE — RD-L3L-19-METRIC-TRANSITION-TARGET-DEDUP

**Verdict:** CERTIFIED  
**Category:** SUB  
**Owners/scope:** s2–s4 unrestricted metric path-cover builders

## Exact frozen program points

- s2 beta zero:
  `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/deps/metric/kernel_catalog_s2.py`,
  `component_data:20-34`.
- s2 beta one:
  `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/deps/cyclic/cyclic_kernel_catalog.py`,
  `component_data:12-25`.
- s3:
  `l3_s3_final_release.zip::l3_s3_final_release/src/gen_metric_records.cpp`,
  adjacency construction `path_covers:29`;
  `l3_s3_final_release.zip::l3_s3_final_release/src/gen_metric_records_stream4_exactparent.cpp:path_covers:43`.
- s4:
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/gen_metric_records.cpp:path_covers:29`;
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/gen_metric_records_stream5.cpp:path_covers:56`;
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/gen_metric_records_stream5_exactparent.cpp:path_covers:43`.

## Complete state, exact predicate, and order

The incoming carrier is
`(complete selected incidence edge set E/em,source incidence f,
source generator/physical exit,cyclic selected order in its rotation class,
incidence-to-index map,proper target,improper target)`. Construct the proper
target first and the improper target second. Keep every target present in the
selected edge set. If the two formulas name the same selected target, retain
one adjacency entry: Python uses `tuple(dict.fromkeys(ts))`; C++ appends the
second only if the first is absent/different. Thus the proper derivation wins
an equality tie, but the retained target vertex is identical.

All downstream reads are the source-to-target adjacency relation, target
indegree, outgoing assignment, cycle/reachability state, and final path
ports. No downstream code reads whether an equal arc was derived by the
proper or improper formula.

## Four obligations and composition

Every selected source incidence initializes with both raw transition
formulas. Every distinct selected target is expanded. Equal target vertices
have identical indegree effects and all later path-cover continuations, so
the final-kept equal arc is a same-site mutual SUB dominator and PM holds.
Terminal path-cover acceptance depends only on the target graph and exact
ports, preserving acceptance. This composes after complete edge-set
generation and before path-cover DFS. s1 is excluded because its missing
improper formula is an invariant reduction certified separately in
`RD-L3L-22`.
