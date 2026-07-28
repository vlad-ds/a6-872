# PRUNE CERTIFICATE — P1-J3-LAYOUT-CACHE

**Verdict:** CERTIFIED  
**Category:** SUB / BND  
**Owner/scope:** `cellclass:d4-l1s1j3-metric`, `T^2S^2K^2` layout DP

## Identity and predicate

Source:
`s1_j3_x0_complete_release/src/three_color_dp.cpp`, `specs` and `canLayout`,
lines 13–14, used at lines 20, 26, 42, and 51–53. The cache key is
`(slot,D,N)` encoded in disjoint bit ranges. The seven-slot `modes` array and
catalogue are immutable for one executable/job. Recursion tries empty first,
then budgets ascending, lengths ascending; it stops at the first suffix that
reaches exact `D=N=0` and caches only the Boolean.

## Full state and downstream reads

DP input is
`(slot,remaining deficiency D,remaining clean components N,modes[7],CATID,C)`.
`C` stores exact `B,L,mode` and full record vectors. Search state separately
holds pattern, component deficiencies, oriented kernels, current masks, and
occurrence counters; `canLayout` is queried only for existence of a resource
suffix and does not return a representative. Later code enumerates every
actual suffix choice afresh.

## Proof and four obligations

By induction from slot seven, `canLayout(slot,D,N)` is true iff some ordered
suffix of explicit empty/nonempty category choices spends exactly `D,N`.
The key contains every varying input; modes/catalogue cannot change.

1. **Initialization:** the exact job totals query `(0,totalD,21)`.
2. **Expansion closure:** a false value excludes only branches with no exact
   resource suffix; a true value does not choose or discard a suffix.
3. **Prune preservation:** every live carrier has a true feasibility state.
4. **Acceptance:** actual DFS, not the cache, enumerates records and verifies
   seams/masks.

Earlier oriented-kernel choices do not affect clean resource feasibility, so
omitting them from this cache key is sound. Later disjointness may kill a
resource-feasible suffix but cannot revive an infeasible one.

## Evidence and conclusion

The independent layout checker reproduces exact row counts for all relevant
deficiency pairs from a declarative universe. Structural induction proves the
full domain. SUB/BND is certified.
