# PRUNE CERTIFICATE — P3-L3-S9-TEN-LOOP-CAP

**Verdict:** CERTIFIED  
**Category:** BND  
**Scope:** `cellclass:d4-l3-s9`

## Exact program point

`solb/solb4_l3_s9_engine.py::expand_full_trees`, loop header line 547 and
cap predicate lines 557–558, source SHA-256
`d2a078552289a00d699e242354175e78120713904b1446ca2c31560915daabf2`.
The function accepts only `max_loops==10`; after emitting the size-ten
qualifying states, it executes `if size == max_loops: break`.

## Full incoming carrier and downstream reads

The carrier is
`(eligible,root_loop,required_loop,loop_class_masks,max_loops=10,size,
levels,components,depth_counts)`, with exact bitmask pairs in `levels`.
Downstream `exact_r2:775–805` reads exact transition counts, every emitted
size, and every selected-loop bitmask; those masks determine the full edge
set passed to metric covers.

## Bound, order, and ties

For a connected incidence tree made from full loops,
`sigma_H = |L_H|-1`. The s9 stratum requires `sigma_H <= 9`, hence every
completion has `|L_H| <= 10`. The code emits size ten before breaking, so the
comparison is non-strict at the theorem boundary. Sizes are visited
increasingly from one through ten. There is no score or tie.

## Four obligations and composition

1. **Initialization:** the root state has one selected loop.
2. **Expansion closure:** before the cap, each level tries every eligible
   unused unique-parent attachment.
3. **Prune preservation:** any putative child of a size-ten tree has at least
   eleven loops and therefore `sigma_H >= 10`, outside the cell.
4. **Acceptance:** all qualifying states at every legal size, including ten,
   are emitted before expansion stops.

The earlier required-loop gate does not remove prefixes from expansion, and
the same-depth ordering retains the boundary. Later metric-cover and port
tests cannot make an eleven-loop carrier legal.
