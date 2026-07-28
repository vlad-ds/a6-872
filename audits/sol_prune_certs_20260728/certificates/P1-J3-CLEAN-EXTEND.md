# PRUNE CERTIFICATE — P1-J3-CLEAN-EXTEND

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Owner:** `cellclass:d4-l1s1j3-metric`; metric/all-object cell
`(e,l,s,Delta,j,x,beta)=(3,1,1,4,3,0,0)`

## Identity and exact behavior

Frozen source:
`s1_j3_x0_complete_release/src/build_clean_catalog.cpp`, `templ`, line 13.
The input is a partial ordered macro chain. Root macros are tried at `q=0..4`;
later macros follow `byI[k3(previous.O)]` in insertion order
`z=0..719, q=0..4`. The code drops an extension exactly when
`b+m.q>B || !disj(used,m.cm)`, and at path length `L` emits exactly when
`b==B`. There is no tie or best-member selection.

## Full state and downstream reads

Incoming raw state is
`(B,L,path,current Macro,used class mask,budget b)`, where
`Macro={z,q,start,exit,loop,cm[120],I[3],O[3]}`. A completed chain becomes
`Cat{B,L,mode,records}` with
`Rec{start:uint16,exit:uint16,c0,c1,l0,l1,l2}`. Consumers read category
`B,L,mode`, ordered endpoints, and all five masks. Raw `z,q,I,O` are used
during generation; `q` is retained in exact category budget and `I/O` in the
ordered endpoints/seam construction.

## Carrier claim and proof

The program-point carrier relation maps a raw clean macro prefix to the
identical `path,b,used` state. A valid simple completion cannot exceed exact
budget `B` and cannot reuse a selected rotation class. Therefore every
dropped child has empty continuation language. At depth `L`, `b!=B` cannot
belong to the exact category.

1. **Initialization:** every root macro with `q<=B` is launched.
2. **Expansion closure:** every seam-compatible macro is visited unless one
   of the two necessary conditions fails.
3. **Prune preservation:** a live carrier itself is retained; no replacement
   or dominator is needed.
4. **Acceptance:** every length-`L`, budget-`B` chain reaches serialization.

The prune occurs before endpoint filtering and packing, so later steps cannot
refund budget or class support. The strict comparison `>` is correct:
equality remains live.

## Finite evidence and conclusion

No finite census is used for soundness; the predicate is the definition of
the exact resource/disjointness stratum. The shipped regeneration obtains the
declarative 125 categories. Thus
`R(u,a) and Cont(u)!=empty => keep(a)` holds at this site.
