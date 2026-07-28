# PRUNE CERTIFICATE — RD-L3L-22-S1-PROPER-ONLY

**Verdict:** CERTIFIED  
**Category:** INV  
**Owners/scope:** s1 two-loop anomaly catalogue only

## Exact frozen identity

- Executable site:
  `l3_s1_complete_release.zip::l3_s1_complete_release/s1_family_search.py`,
  `component_data_proper:15-32`; owning DFS `k_path_covers:34-76`;
  catalogue caller `two_loop_kernels:110-124`.
- Frozen proof:
  `l3_s1_complete_release.zip::l3_s1_complete_release/L3_S1_COMPLETE_OBSTRUCTION.md:23-24`.
- Production serialization:
  `l3_s1_complete_release.zip::l3_s1_complete_release/export_all_k2.py:2-13`.

## Complete state, exact omission predicate, and order

The incoming carrier is
`(total surplus s=1,complete selected incidence set E,
per-rotation-class cyclic selected generator lists,generator-to-edge map,
source selected generator p,next selected generator y,physical exit u)`.
For each source, the code keeps the selected proper target
`tau2(u)` when present and does not construct the general improper target
`shift(y)`. Classes and selected generators are processed in dictionary/
sorted cyclic order; no representative tie is used.

A genuinely additional improper selected target distinct from the proper
target requires three selected generators in the same rotation class:
source cut, skipped cut, and target cut. That class contributes at least
`degree-1>=2` to total surplus, contradicting `s=1`. If the two formulas
coincide, the proper target already carries the arc.

Downstream reads the resulting exact adjacency graph, indegrees/outgoing
assignments, path starts/exits, and complete support masks; it does not read a
transition-type label.

## Four obligations and composition

Every s1 selected edge set initializes under the total-surplus-one invariant.
For every source, the proper-only adjacency equals the full unrestricted
selected-target adjacency by the proof above, so every raw expansion has an
implemented expansion. The omitted distinct-improper case is unreachable;
the equal-target case has an identical same-site carrier, establishing PM.
Path-cover acceptance therefore matches the unrestricted graph. The
invariant is label-equivariant, but the owner remains canonical because its
separate repeated-component reduction consumes H2-prime.
