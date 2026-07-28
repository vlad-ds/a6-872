# PRUNE CERTIFICATE — P1-J3-PATH-ORDER-NORMALIZE

**Verdict:** CERTIFIED  
**Category:** O7  
**Owner/scope:** `cellclass:d4-l1s1j3-metric`, all component-kernel consumers

## Identity and behavior

Source:
`s1_j3_x0_complete_release/src/build_component_kernel.cpp`, `build`, line 6.
The unordered path endpoint pairs are first sorted lexicographically.
`ord=[0,...,kpaths-1]` is then run through every `next_permutation`, restoring
all chronological path orders. For each order, `norm(first_start)` computes
the unique symbol relabeling sending its first physical start to identity;
the code transports every path endpoint and every class/loop mask.

The sort is deterministic setup, not a representative prune. O7 is the
subsequent `S_6` normalization.

## Full state and downstream reads

Input is
`(ordered candidate paths, selected E, full Mask, first_start, relabeling a)`.
Packed output is
`Ker{ordered p[2*kpaths],c0,c1,l0,l1,l2}`. Consumers distinguish every path
position, both endpoints, and all five masks; all are transported. Immutable
future data `W,pl,pc,loop support,REL,ALPHA` are symbol-equivariant.

## O7 proof and obligations

Every `S_6` orbit of a chronologically ordered kernel has a member whose first
start is identity, and the relabeling is invertible. Sorting loses nothing
because all `kpaths!` orders are subsequently enumerated.

1. **Initialization:** every path cover reaches the sorted list.
2. **Expansion closure:** every chronological order reaches exactly one
   normalized orbit representative.
3. **Prune preservation/O7:** inverse relabeling maps every continuation of
   the raw kernel to a continuation of the representative, including all
   later-read masks and endpoints.
4. **Acceptance:** W3, disjointness, and exact terminal coverage are invariant
   under relabeling.

This quotient precedes set dedup. The dedup key contains all transported
future fields, so composition is safe.

## Finite evidence and conclusion

`audits/sol_gaps_task_b_20260728/task_b_equivariance_receipt.json`
independently checks all 720 relabelings, 518,400 point images, W3
successor/predecessor edges, loop/class support images, alpha maps, and
inverse normalizers. O7 is certified; it is not counted as O6.
