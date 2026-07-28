# PRUNE CERTIFICATE — P1-J3-PROPER-TRANSITION-ONLY

**Verdict:** CERTIFIED  
**Category:** INV  
**Owner/scope:** `cellclass:d4-l1s1j3-metric`, metric/all-object cell
`(3,1,1,4,3,0,0)`

## Identity and predicate

Source:
`s1_j3_x0_complete_release/src/build_component_kernel.cpp`, `build`, line 6.
For each selected incidence the only internal successor considered is the
proper transition obtained by advancing in `corder[c]`, applying `ush`, then
`t2`; adjacency is installed only if the target incidence is selected.
Improper transition choices are not materialized.

## Full state and downstream reads

Input is the complete selected incidence tree
`E={(class,loop)}`, exact global surplus `s=1`, component
`(nloops,kpaths,d)`, physical state for every incidence, and immutable
`corder,pl,pc,ush,t2`. Downstream reads the resulting adjacency, every ordered
path start/exit, and full class/loop masks. Packed
`Ker{ordered p, c0,c1,l0,l1,l2}` retains all later-read fields.

## Invariant proof

At global surplus one, exactly one selected class vertex has degree two and
all other selected class vertices have degree one. A genuine improper
weight-two transition requires source cut, skipped next cut, and target cut
in one rotation class, hence degree at least three and class surplus at least
two. Therefore no raw object in this metric cell has an improper transition.

1. **Initialization:** every exact selected incidence tree enters adjacency
   construction.
2. **Expansion closure:** every transition possible in a live `s=1` carrier
   is the proper successor and is represented.
3. **Prune preservation:** the omitted improper branch has no live carrier;
   the invariant applies after the earlier exact-tree filters.
4. **Acceptance:** every valid proper-transition path cover remains available.

Production order is important: the argument uses the exact global cell
coordinate before any record abstraction. Relabeling and dedup occur later
and preserve degree/surplus.

## Evidence and conclusion

The proof is structural and independent of the generator under test; it is
also the basis of the release's metric/all-object scope. Thus every live
carrier satisfies the proper-transition invariant.
