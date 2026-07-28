# PRUNE CERTIFICATE — P1-J3-PATH-COVER

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Owner/scope:** `cellclass:d4-l1s1j3-metric`, beta-zero component kernels

## Identity and exact predicate

Source:
`s1_j3_x0_complete_release/src/build_component_kernel.cpp`, `build`, line 6.
Let `n=|E|` and `av` be the bit mask of available proper transitions. Submasks
are visited as `use=av,(use-1)&av` down to zero. A submask is retained iff:

- `popcount(use)==n-kpaths`;
- no target has indegree greater than one;
- the selected functional digraph has no directed cycle;
- exactly `kpaths` vertices have indegree zero;
- walks from those starts never revisit a vertex; and
- their union contains all `n` vertices.

Vertex/start scans are ascending index order. No tie or partial cover wins.

## Full state and downstream reads

Incoming state is exact
`(nloops,kpaths,d,E,sp[n],ep[n],adj[n],av,use,indeg,nx,state,starts,seen)`.
Every `E` entry is `(class,loop)` and immutable transition tables are carried
from the prior site. Downstream reads the complete ordered list of path
`(start,exit)` pairs and all class/loop support bits; these become
`Ker{p[2*kpaths],Mask{c0,c1,l0,l1,l2}}`.

## Proof and four obligations

An acyclic cover of `n` vertices by exactly `kpaths` nonempty directed paths
has exactly `n-kpaths` arcs, indegree at most one, no directed cycle, exactly
`kpaths` starts, and covers every vertex. Conversely these checks construct
exactly such a cover.

1. **Initialization:** every transition submask of `av` is visited.
2. **Expansion closure:** every valid proper path cover satisfies every
   predicate and reaches endpoint construction.
3. **Prune preservation:** a rejected submask is not a legal incoming path
   cover and carries no completion.
4. **Acceptance:** every legal cover is passed to all chronological orders.

All comparisons are equality tests for the exact stratum. The final seen
check prevents a disconnected functional fragment from surviving. Later
normalization does not affect path-cover legality.

## Conclusion

The predicates are a bidirectional characterization, so no finite sample is
needed. The direct PM implication holds.
