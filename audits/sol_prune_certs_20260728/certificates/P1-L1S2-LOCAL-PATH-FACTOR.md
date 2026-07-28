# PRUNE CERTIFICATE — P1-L1S2-LOCAL-PATH-FACTOR

**Verdict:** CERTIFIED  
**Category:** INV/BND/DIRECT  
**Owner/scope:** `cellclass:d4-l1s2j3-f1pp`, beta-one component factors

## Site and exact predicates

`solb/fixed_e_port_filter.py`, `component_factors`, lines 451–582:

- only moves whose target remains in the component are offered (458–464);
- recursion rejects too many selected edges or inability to reach the exact
  edge target (552–557);
- target indegree is at most one and `closes_cycle` rejects cycles (495–505,
  563–574);
- emit requires exactly `1+extra` starts and visits every node (507–527);
- an improper move is rejected when its skipped-arc obligation lies later in
  the same block; cross-block obligations are retained exactly (529–550).

Sources are ordered by `(number of choices,node ID)`; physical moves precede
the endpoint choice. These affect enumeration order only.

## Carrier and downstream reads

Incoming:
`(component_nodes, exact proper/improper Move2 rows, successor partial map,
indegree map, selected_edges, extra)`. Kept factor:
`(ordered blocks of arc IDs, sorted external_improper(block,arc))`.
Downstream converts every block's physical start/end into a port edge and
uses every block count; obligations are already discharged locally or
retained across blocks.

## Four obligations

1. Initialization: each source receives all internal proper and improper
   physical moves plus the endpoint alternative.
2. Expansion: every functional path cover chooses exactly one alternative
   per source and is reached regardless of source order.
3. Prune: edge-count, indegree, acyclicity, start-count, coverage, and
   improper-order predicates are necessary conditions for a valid metric
   factor. Remaining-count cutoffs are universal arithmetic bounds.
4. Acceptance: emitted blocks cover the component once, obey all internal
   obligations, and expose all unresolved cross-block obligations.

No support or port field is projected before it ceases to be read.
