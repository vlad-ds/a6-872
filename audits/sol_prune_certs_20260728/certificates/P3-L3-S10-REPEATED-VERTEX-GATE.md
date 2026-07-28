# PRUNE CERTIFICATE — P3-L3-S10-REPEATED-VERTEX-GATE

**Verdict:** CERTIFIED  
**Category:** INV  
**Scope:** `cellclass:d4-l3-support`, s10 d1 exact-kernel branch

## Exact program point

`pro/r0r1/superperm_certificate_pipeline/
three_chain_delta3_certificates.py::two_path_covers.rec`, lines 125–131,
especially `if u in seen: return`, source SHA-256
`2a02cb8c4b9063d20c1e5ce562b058f37af8b60481b03acc419880b1978aea2d`.

## Full incoming carrier and downstream reads

The carrier is
`(selected_edges,edges,n,idx,gens,exits,adj,order,out,indeg,k=n,chosen,
starts,seen,paths,st,path,u)`. It arrives with two distinct starts and an
acyclic functional successor graph. Retained walks produce complete ordered
edge paths, starts, and exits. S10 `candidate_search:56–61` reads both start
keys, both exits for port weights, and retains every ordered edge in a found
witness.

## Predicate, order, and ties

Starts are walked in increasing vertex-index order; successors follow the
unique `out[u]`. The exact predicate is membership of the current vertex ID
in the full cross-path `seen` set. There is no partial identity, score, or
tie.

## Four obligations and composition

1. **Initialization:** `seen` is empty before the first of the two exact
   starts is walked.
2. **Expansion closure:** each successor is appended in order until `-1`;
   cycle rejection guarantees termination.
3. **Prune preservation:** encountering an already-seen selected-edge vertex
   means the two walks overlap or a walk repeats a vertex. Such records are
   not vertex-disjoint paths and have empty two-path-cover acceptance
   language.
4. **Acceptance:** every unseen visited vertex is preserved in its exact
   ordered path and translated without loss to start/exit/edge fields.

This check preserves the two-start, acyclic, indegree-one incoming invariant
and establishes disjointness for the following complete-coverage gate.
