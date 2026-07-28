# PRUNE CERTIFICATE — P3-L3-METRIC-PATH-INVARIANTS

**Verdict:** CERTIFIED  
**Category:** INV / DIRECT  
**Scope:** all l3 exact-kernel consumers

## Identity and schema

- Source/function: `solb/solb4_metric_path_covers.py::k_path_covers`
- Lines: 257–301 and 304–314
- Carrier: exact normalized edges plus `outgoing[]`, `indegree[]`, depth, and
  chosen-link count
- Emitted path: `(generator_start,physical_exit,ordered_edge_path)`

Predicates reject indegree greater than one, directed cycles, the wrong number
of indegree-zero starts, repeated vertices, or incomplete edge coverage.
These are exactly the invariants of a vertex-disjoint cover by `k` nonempty
directed paths. There is no score or tie.

## Four obligations

1. **Initialization:** every edge has no outgoing link and indegree zero.
2. **Expansion closure:** every adjacency choice consistent with indegree at
   most one is explored.
3. **Prune preservation:** any rejected branch violates a necessary path-cover
   invariant and has empty acceptable continuation language.
4. **Acceptance:** `_validate_cover` rechecks every edge, transition, start,
   exit, path count, and disjoint coverage.

Stable source order changes traversal only. These invariants compose with the
exact-link bound and full-record answer dedup. No independent finite cover
receipt is claimed; the proof is definition-level and universal.

