# PRUNE CERTIFICATE — P1-L2J1-EMPTY-TAIL-UNREACHABLE

**Verdict:** CERTIFIED (vacuous live frontier)  
**Category:** INV/DIRECT  
**Owner/scope:** `cellclass:d4-l2j1-column`, `s1_d1_three_slot.py`
empty-third-region branch

At `s1_d1_three_slot.py` lines 47–69, empty regions are represented by
`None`, but line 69 counts a completion only under `if z and ...`. For
`empty_region==2`, `z` is `None`, so this syntactic gate would discard any
carrier reaching it. This certificate does not claim the predicate is
generically sound.

The independent regression
`receipts/check_l2j1_empty_tail.py` constructs the carrier universe from the
clean-room engine SHA-256
`02fa0da2790320245c7cb83924f4326b7cbc64a54ced0ef42ffab5a738f5c230`,
not from the release generator. It covers all 230 kernels, six ordered slot
types, both possible split regions, and the live source's redundant outer
iteration: 16,560 configurations. Zero carrier survives the earlier exact
seam and class/loop-disjointness checks to the line-69 program point.

Full would-be carrier is
`(kernel ports/masks,ordered split/single specs,e=2,r in {0,1},x,y,z=None,
accumulated masks)`. Downstream would read only the two nonempty records and
kernel masks. Initialization and expansion are independently covered; the
line-69 drop has empty incoming frontier; prune and acceptance obligations are
therefore vacuous for this frozen owner. Any reuse on a changed frontier
requires replacing `if z and ...` with explicit empty-record identity logic.

Receipt SHA-256 is
`c1250b839dc39692186ed391b093e2234e3cdb5e9d398dfb3dd0d09bd05919ac`.
