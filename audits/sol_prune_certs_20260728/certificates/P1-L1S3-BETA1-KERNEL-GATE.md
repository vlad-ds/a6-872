# PRUNE CERTIFICATE — P1-L1S3-BETA1-KERNEL-GATE

**Verdict:** CERTIFIED  
**Category:** INV/DIRECT  
**Owner/scope:** `cellclass:d4-l1s3j3-delta2`, beta-one local full-component
branch, independent of beta-zero packet keys

## Site and predicates

`source/enumerate_full_beta1_small.py`, lines 7–26. For each branch loop
count `L` in `{2,3}`, all `combinations(range(144),L)` are visited. A tuple is
retained iff its incidence support gives
`beta=5L-|union(classes)|-L+1 == 1` and the loop-intersection graph is
connected. Every retained component's complete incidence edge set is sent to
`component_ports`.

Combination order is lexicographic. The connectivity DFS start at vertex zero
is merely a deterministic test of a symmetric graph predicate.

## Full carrier and downstream reads

Incoming carrier is `(L,loop tuple,each loop's five-class support,intersection
graph,full sorted incidence edges,beta)`. Downstream reads the full edge set
to generate arc starts/endpoints and all one-block metric trails.

## Four obligations

1. Initialization: the branch theorem restricts the required full rank-one
   components to two or three loop vertices; every tuple in those universes
   is visited.
2. Expansion: exact class-union arithmetic and graph connectivity retain
   every connected beta-one component in scope.
3. Prune: beta other than one or a disconnected incidence graph is not a
   full connected beta-one component and cannot satisfy this branch role.
4. Acceptance: all retained exact incidences reach the complete port DFS.

The frozen/replayed counts are 360 two-loop and 8,160 three-loop kernels.
