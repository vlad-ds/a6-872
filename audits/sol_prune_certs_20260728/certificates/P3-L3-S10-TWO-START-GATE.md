# PRUNE CERTIFICATE — P3-L3-S10-TWO-START-GATE

**Verdict:** CERTIFIED  
**Category:** INV / DIRECT  
**Scope:** `cellclass:d4-l3-support`, s10 d1 exact-kernel branch

## Exact program point

`pro/r0r1/superperm_certificate_pipeline/
three_chain_delta3_certificates.py::two_path_covers.rec`, lines 122–124,
source SHA-256
`2a02cb8c4b9063d20c1e5ce562b058f37af8b60481b03acc419880b1978aea2d`.
The exact predicate constructs
`starts=[i for i in range(n) if indeg[i]==0]` and drops unless
`len(starts)==2`.

## Full incoming carrier and downstream reads

The carrier is
`(selected_edges,edges,n,idx,gens,exits,adj,order,out,indeg,k=n,chosen,
starts)`. It arrives with exact link count, indegree at most one, and no
directed cycle. Each retained start seeds a full successor walk and is
translated to `gens[first_edge]`. The s10 consumer at
`candidate_search:56–61` builds a dictionary from both generator starts,
requires the fixed `A` and candidate `a2`, reads both exits, and retains both
complete paths.

## Predicate, order, and ties

Start IDs are collected in increasing sorted-edge index order. Equality two
is retained. Because the IDs are distinct, there is no tie; later canonical
sorting uses their distinct generator starts.

## Four obligations and composition

1. **Initialization:** complete `indeg` is initialized to zero and updated
   exactly with every chosen link.
2. **Expansion closure:** all certified DFS children preserve exact indegree
   counts.
3. **Prune preservation:** the declared object is exactly two nonempty
   directed paths, so any accepted cover must have exactly two indegree-zero
   vertices. A different count cannot satisfy the consumer's two-start
   schema.
4. **Acceptance:** both retained starts are walked and their complete start,
   exit, and edge sequence are recorded.

Exact `n-2` links plus the indegree-one invariant also implies two zero
indegrees; this explicit check is a redundant fail-closed validation that
preserves the same invariant before path construction.
