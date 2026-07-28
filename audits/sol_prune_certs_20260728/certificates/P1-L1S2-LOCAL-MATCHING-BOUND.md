# PRUNE CERTIFICATE — P1-L1S2-LOCAL-MATCHING-BOUND

**Verdict:** CERTIFIED  
**Category:** BND  
**Owner/scope:** `cellclass:d4-l1s2j3-f1pp`, beta-one component factors

## Site and predicate

`solb/fixed_e_port_filter.py`, `component_factors`, lines 451–490.
For one exact incidence component and each `extra in 0..max_extra`, the code
needs `target_edges=n_nodes-(1+extra)`. It computes the maximum bipartite
matching size in the graph whose left vertices are source arcs and whose
right vertices are target arcs, with an edge for every physical internal
weight-two move. It skips the stratum iff
`target_edges < 0 or target_edges > maximum_edges`.

## Carrier and downstream reads

Carrier:
`(component_nodes, moves2[source]=(target,obligation_arc,improper),
extra, target_edges)`. Downstream reads the complete selected successor map,
path blocks, and improper obligations; it never reads matching augmenting
paths or their order.

## Four obligations

1. Initialization: all physical internal moves are present in the bipartite
   adjacency.
2. Expansion: every legal path cover with `1+extra` blocks selects exactly
   `target_edges` moves, with at most one selected move per source and target.
3. Prune: those moves are a matching, so their count cannot exceed the
   maximum matching cardinality. Negative target count is impossible.
4. Acceptance: no carrier satisfying the bound is accepted here; every such
   carrier continues to the exact successor-map DFS.

The comparison is strict in the correct direction: equality to the maximum
survives.
