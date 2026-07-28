# PRUNE CERTIFICATE — P3-L3-S9-USED-LOOP-SKIP

**Verdict:** CERTIFIED  
**Category:** INV / DIRECT  
**Scope:** `cellclass:d4-l3-s9`

## Exact program point

`solb/solb4_l3_s9_engine.py::expand_full_trees`, lines 560–564,
source SHA-256
`d2a078552289a00d699e242354175e78120713904b1446ca2c31560915daabf2`.
For an expansion proposal `loop_id`, the exact predicate
`(selected_loops >> loop_id) & 1` skips an already-selected loop.

## Full incoming carrier and downstream reads

The carrier is
`(eligible,root_loop,required_loop,loop_class_masks,size,
selected_loops,selected_classes,loop_id,next_level)`. The selected-loop and
class masks are complete; no multiplicity/history field exists. Downstream
`exact_r2:785–805` reads size and every selected loop, reconstructs the full
incidence set, and computes metric covers. It never reads an insertion
history or loop multiplicity.

## Predicate, order, and ties

The predicate is the exact membership bit. Eligible IDs are tried in their
tuple order after each current frontier state; frontier set order may vary.
Neither affects the set of new masks. There is no preferred equal state or
tie-break.

## Four obligations and composition

1. **Initialization:** the root mask contains the root loop exactly once.
2. **Expansion closure:** every eligible loop not yet in the mask proceeds
   to the certified attachment predicate.
3. **Prune preservation:** components are sets of loop IDs. Selecting the
   same loop again is not a new incidence component and cannot be a legal
   distinct-loop tree extension; treating it as a new depth would falsify
   the loop-count resource without adding any downstream-readable field.
4. **Acceptance:** every legal distinct-loop set remains reachable and is
   emitted with its exact size and mask.

This invariant is established before the unique-parent test and frontier
dedup. Those later sites operate only on distinct-loop carriers.
