# PRUNE CERTIFICATE — RD-L3L-20-PATH-COVER-FEASIBILITY

**Verdict:** CERTIFIED  
**Category:** INV / BND / DIRECT  
**Owners/scope:** all four low-s metric path-cover catalogues

## Exact frozen program points

- s1:
  `l3_s1_complete_release.zip::l3_s1_complete_release/s1_family_search.py`,
  `k_path_covers:34-76`.
- s2 beta zero:
  `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/deps/metric/kernel_catalog_s2.py`,
  `k_path_covers:36-76`.
- s2 beta one:
  `l3_s2_complete_release_v2.zip::l3_s2_complete_release_v2/deps/cyclic/cyclic_kernel_catalog.py`,
  `k_path_covers:26-58`.
- s3:
  `l3_s3_final_release.zip::l3_s3_final_release/src/gen_metric_records.cpp:path_covers:29-32`;
  `l3_s3_final_release.zip::l3_s3_final_release/src/gen_metric_records_stream4_exactparent.cpp:path_covers:43-46`.
- s4:
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/gen_metric_records.cpp:path_covers:29-32`;
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/gen_metric_records_stream5.cpp:path_covers:56-59`;
  `l3_s4_complete_release.zip::l3_s4_complete_release/src/gen_metric_records_stream5_exactparent.cpp:path_covers:43-46`.

## Complete incoming/partial state and future reads

The carrier is
`(complete selected edge list and index map,legal adjacency list per source,
requested kpaths,source processing order,partial out[] assignment,
indeg[],chosen arc count,current recursion index,distinguished A incidence,
generator/exit map)`. Future terminal construction reads every outgoing arc,
indegree, starts, reachability, ordered path endpoints, and the unchanged
complete class/loop masks.

## Exact predicate and order

Sources are ordered by ascending adjacency-list length (ties may appear in
container order; this affects traversal only). For each source, try no
outgoing arc and then every legal target in adjacency order, keeping a target
only when its indegree is zero. Let `need=|E|-kpaths`. Drop a partial state
iff `chosen>need` or `chosen+remaining<need`. At the leaf keep exactly when:
`chosen==need`, no directed cycle, exactly `kpaths` indegree-zero starts,
paths are vertex-disjoint, and their union visits all selected incidences.
s2–s4 normalized two-path builders additionally require `A` to be one start.

## Four obligations and composition

The all-`-1` outgoing assignment initializes the full selected graph.
Every distinct legal arc/no-arc choice is expanded; the chosen-count interval
is an exact monotone bound, and indegree/cycle/reachability tests are
necessary and sufficient for a spanning disjoint union of `kpaths` simple
directed paths. Thus every rejected partial/leaf carrier has no valid path
cover, proving PM. Every kept leaf emits its exact ordered endpoints and
masks, preserving acceptance. Transition-target equality and state dedup
precede this site and preserve its complete adjacency relation; root
normalization and observable dedup follow it.
