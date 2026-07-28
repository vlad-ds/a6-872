# PRUNE CERTIFICATE — P3-L3-S10-CYCLE-REJECTION

**Verdict:** CERTIFIED  
**Category:** INV  
**Scope:** `cellclass:d4-l3-support`, s10 d1 exact-kernel branch

## Exact program point

`pro/r0r1/superperm_certificate_pipeline/
three_chain_delta3_certificates.py::two_path_covers`, `has_cycle` lines
101–113 and the terminal `has_cycle()` disjunct at lines 119–121, source
SHA-256
`2a02cb8c4b9063d20c1e5ce562b058f37af8b60481b03acc419880b1978aea2d`.
The terminal is dropped iff following `out` encounters a currently visiting
vertex.

## Full incoming carrier and downstream reads

The carrier is
`(selected_edges,edges,n,idx,gens,exits,adj,order,out,indeg,k=n,chosen,
state,v,u,stack)` during the exact cycle scan. `out` and `indeg` contain all
selected links. A retained terminal yields two complete
`(start,exit,edge_path)` records; s10 `candidate_search:56–61` reads starts,
exits, and the full records.

## Predicate, order, and ties

Vertices are scanned in increasing index order and each functional `out`
chain in successor order. The three-state marking is exact; a back-edge to
state one is precisely a directed cycle. Scan order cannot change whether a
cycle exists. There is no representative or tie.

## Four obligations and composition

1. **Initialization:** each terminal supplies the complete functional
   successor array; the scan initializes every mark to zero.
2. **Expansion closure:** the DFS phase has tried every legal link/no-link
   choice not removed by earlier certified gates.
3. **Prune preservation:** a directed cycle has no start-to-exit path and
   cannot be a member of a two-path forest, so its acceptance language is
   empty.
4. **Acceptance:** every acyclic terminal proceeds to exact start and
   coverage construction with the unchanged complete arrays.

The indegree gate holds for all terminals reaching this site. Later path
walks are therefore finite after this rejection, and no later quotient can
turn a cycle into a path cover.
