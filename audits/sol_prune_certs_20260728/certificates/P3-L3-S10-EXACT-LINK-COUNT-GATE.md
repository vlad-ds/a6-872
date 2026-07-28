# PRUNE CERTIFICATE — P3-L3-S10-EXACT-LINK-COUNT-GATE

**Verdict:** CERTIFIED  
**Category:** DIRECT / BND  
**Scope:** `cellclass:d4-l3-support`, s10 d1 exact-kernel branch

## Exact program point

`pro/r0r1/superperm_certificate_pipeline/
three_chain_delta3_certificates.py::two_path_covers.rec`, lines 119–121,
first disjunct `chosen != n-2`, source SHA-256
`2a02cb8c4b9063d20c1e5ce562b058f37af8b60481b03acc419880b1978aea2d`.

## Full incoming carrier and downstream reads

The terminal carrier is
`(selected_edges,edges,n,idx,gens,exits,adj,order,out,indeg,k=n,chosen)`.
Every source decision is fixed in `out`; `indeg` is complete. Retained
terminals derive the exact two start/exit/path records. The s10 consumer
`candidate_search:56–61` reads their starts and exits and stores the complete
records in any found witness.

## Predicate, order, and ties

The exact keep equality is `chosen == n-2`; both smaller and larger values
are rejected. DFS order is stable nondecreasing adjacency length, ties by
sorted-edge index, with no-link before legal link targets. This changes when
a terminal arrives, not the equality. There is no score or tie survivor.

## Four obligations and composition

1. **Initialization:** `chosen=0` exactly counts selected links.
2. **Expansion closure:** the no-link branch preserves it and each link
   branch increments it exactly once.
3. **Prune preservation:** a spanning forest of exactly two nonempty directed
   paths on `n` selected-edge vertices has `n-2` links. At `k=n` no later
   choice can change the count.
4. **Acceptance:** equality is retained and passed to the cycle, start, and
   coverage validations that construct the complete cover record.

The preceding reachability bound is a sound early version of this same exact
terminal requirement. The terminal check remains explicit and composes with
all following structural invariants.
