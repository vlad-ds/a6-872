# PRUNE CERTIFICATE — P3-L3-S10-INDEGREE-ONE-GATE

**Verdict:** CERTIFIED  
**Category:** INV  
**Scope:** `cellclass:d4-l3-support`, s10 d1 exact-kernel branch

## Exact program point

`pro/r0r1/superperm_certificate_pipeline/
three_chain_delta3_certificates.py::two_path_covers.rec`, lines 140–145,
source SHA-256
`2a02cb8c4b9063d20c1e5ce562b058f37af8b60481b03acc419880b1978aea2d`.
For proposed link `v -> t`, the exact drop predicate is `bool(indeg[t])`;
only a target with current indegree zero is linked.

## Full incoming carrier and downstream reads

The carrier is
`(selected_edges,edges,n,idx,gens,exits,adj,order,out,indeg,k,chosen,v,t)`.
All prior source choices remain in the full `out` and `indeg` arrays. Terminal
construction reads `indeg` for starts and `out` for ordered paths. S10
`candidate_search:56–61` then reads both generator starts, both exits, and
the complete edge sequences.

## Predicate, order, and ties

`indeg[t]` is an exact integer count maintained by lines 143–145; it is zero
or one under the invariant. Sources use stable nondecreasing adjacency
length, ties by sorted-edge index. The no-link branch is first; target order
is the exact deduplicated adjacency order. No score or equal-target tie
remains.

## Four obligations and composition

1. **Initialization:** every indegree begins at zero.
2. **Expansion closure:** for the current source, the no-link child and every
   adjacency child whose target has indegree zero are tried; backtracking
   restores the exact count.
3. **Prune preservation:** a directed path vertex has at most one
   predecessor. Adding a second predecessor makes the carrier incapable of
   being a disjoint union of paths.
4. **Acceptance:** all choices consistent with indegree at most one reach the
   terminal exact-count, cycle, start, and coverage gates.

Earlier adjacency dedup preserves distinct target identities. This gate
establishes the indegree invariant used by every terminal certificate.
