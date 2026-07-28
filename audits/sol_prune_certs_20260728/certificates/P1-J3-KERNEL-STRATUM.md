# PRUNE CERTIFICATE — P1-J3-KERNEL-STRATUM

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Owner/scope:** `cellclass:d4-l1s1j3-metric`, beta-zero one- and two-loop
component catalogues

## Identity and exact order

Source:
`s1_j3_x0_complete_release/src/build_component_kernel.cpp`, `build`, line 6.
For each retained loop tuple the code:

1. sets `N=all.size()`, `sel=N-d` and drops if `sel<kpaths`;
2. visits subset integers `sm=0..(1<<N)-1`, keeping exact
   `popcount(sm)==sel`;
3. sorts/deduplicates selected incidence pairs and requires `|E|==sel`;
4. requires `tree(E)`, implemented as `|E|=|nodes|-1` plus a full
   connectivity traversal.

There is no tie or extremal representative.

## Full state and downstream reads

Incoming state is exact
`(nloops,kpaths,d,loop IDs,all incidences,sm,E)`, where each incidence is
`(class ID,loop ID)`. Immutable tables are
`LC,GEN,pl,pc,corder,sh,ush,t2`. Downstream reads the entire `E` to construct
proper-transition adjacency, ordered path endpoints, and complete class/loop
masks. Output is
`Ker{ordered endpoint pairs,Mask{c0,c1,l0,l1,l2}}`.

## Direct claim and four obligations

Deficiency `d` means exactly `N-d` selected incidences. A cover by `kpaths`
nonempty paths needs at least `kpaths` selected incidences. The beta-zero
component is exactly a connected bipartite tree. Duplicate incidence removal
cannot erase a valid object because selected incidences are a set.

1. **Initialization:** every subset of the underlying incidence list is
   visited in integer order.
2. **Expansion closure:** every exact-deficiency tree reaches path-cover
   construction.
3. **Prune preservation:** each rejected record violates a defining incoming
   stratum invariant and has no live raw carrier.
4. **Acceptance:** every exact tree is passed unchanged to all transition
   subsets.

The comparison `sel<kpaths` is strict: equality, one incidence per path, is
kept. No later step can create incidences or repair connectivity.

## Evidence and conclusion

Soundness is definitional rather than census-based. Frozen binary headers bind
the exact `(nloops,kpaths,d)` strata, and the release verifier checks their
record sizes/counts. The direct prune-preservation implication holds.
