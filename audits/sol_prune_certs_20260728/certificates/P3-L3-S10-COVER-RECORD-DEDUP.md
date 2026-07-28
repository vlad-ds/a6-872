# PRUNE CERTIFICATE — P3-L3-S10-COVER-RECORD-DEDUP

**Verdict:** CERTIFIED  
**Category:** SUB  
**Scope:** `cellclass:d4-l3-support`, s10 d1 exact-kernel branch

## Exact program point

`pro/r0r1/superperm_certificate_pipeline/
three_chain_delta3_certificates.py::two_path_covers`, `ans=set()` at line 99
and insertion at line 135, source SHA-256
`2a02cb8c4b9063d20c1e5ce562b058f37af8b60481b03acc419880b1978aea2d`.
Set insertion discards a cover iff its complete canonical pair of path
records equals an already retained pair.

## Full incoming carrier and downstream reads

The dedup carrier is
`(selected_edges,canonical_paths)`, where each of the two canonical paths is
the full `(generator_start,physical_exit,ordered_edge_path)` tuple. Immutable
component maps and the selected-edge set are shared for the call. S10
`candidate_search:56–61` reads every start, both corresponding exits, and
retains the complete path tuples in a found witness; it reads no DFS history.

## Predicate, order, ties, and dominator

Equality is recursive Python tuple equality over every start, exit, and
ordered edge, not a hash-only or partial-key comparison. The retained equal
record is final-kept at this same set site. DFS discovery order may select
which equal construction arrives first; the values are identical and there
is no score/tie. `return sorted(ans)` at line 149 changes output order only.

## Four obligations and composition

1. **Initialization:** every structurally accepted terminal constructs both
   full path records before insertion.
2. **Expansion closure:** equal canonical records expose the same starts,
   exits, edges, and selected-edge cover to all later consumers.
3. **Prune preservation:** the final-kept equal record has exactly the same
   continuation and acceptance language as every discarded construction
   history.
4. **Acceptance:** every field read by the fixed-start, port-weight, and
   witness consumer is part of the equality key.

The preceding O7 sort first removes only path labels; this SUB site then
removes exact equal canonical values. Their composition preserves the full
consumer-visible carrier.
