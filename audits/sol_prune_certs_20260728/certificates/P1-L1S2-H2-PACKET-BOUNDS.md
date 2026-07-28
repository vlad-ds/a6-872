# PRUNE CERTIFICATE — P1-L1S2-H2-PACKET-BOUNDS

**Verdict:** CERTIFIED  
**Category:** BND/INV  
**Owner/scope:** `cellclass:d4-l1s2j3-f1pp`, beta-zero `h=2` relaxation

## Site and predicates

Immutable release `s2_beta0_h2_packet_release.zip`, SHA-256
`bbca59b10d0c977fc5429311c7953771515be663a36a808f04edaa9c519d8d1d3`.
Archive member
`h2_packet_release/source/packet_filter_s2_beta0_h2.cpp`,
`PacketSearch::rec`, lines 62–78:

- reject when `missing_owners > 4 * remaining_columns`;
- reject when `popcount(twice)>3`;
- select an uncovered owner having the fewest currently compatible columns;
- reject when no uncovered pivot exists or its compatible count is zero.

Tie order is ascending owner ID. It changes branch order, not the column set.

## Carrier and downstream reads

State is
`(used[21],twice[21],used packets[180],depth,selected column IDs,all column
owner masks)`. Downstream reads the exact masks and selected rows.

## Four obligations

1. Initialization: depth zero has empty masks and all columns.
2. Expansion: one column can introduce at most four missing owners, so the
   first bound is universal over every completion.
3. Prune: duplicated-owner count is monotone; no solution can reduce a count
   above three. Every complete solution must contain a column covering every
   uncovered pivot, so a zero compatible list is impossible to repair.
4. Acceptance: equality cases survive; all compatible columns at the chosen
   pivot are enumerated.

Both numeric comparisons use strict `>`; reachable equality is retained.
