# PRUNE CERTIFICATE — P3-L3-S9-UNIQUE-ATTACHMENT-GATE

**Verdict:** CERTIFIED  
**Category:** INV  
**Scope:** `cellclass:d4-l3-s9`

## Exact program point

`solb/solb4_l3_s9_engine.py::expand_full_trees`, lines 565–572,
source SHA-256
`d2a078552289a00d699e242354175e78120713904b1446ca2c31560915daabf2`.
For an unused eligible loop with full `support`, the exact keep predicate is
`(support & selected_classes).bit_count() == 1`.

## Full incoming carrier and downstream reads

The carrier is
`(eligible,root_loop,required_loop,loop_class_masks,size,
selected_loops,selected_classes,loop_id,support,next_level)`. Both masks are
complete, and `support` is the exact five-class support of `loop_id`.
Downstream `exact_r2:785–805` reads all loop IDs in the final mask, rebuilds
their exact class-loop incidences, and submits those edges to metric covers;
the emitted size is read in all per-size counters.

## Predicate, order, and ties

The overlap cardinality is computed exactly by bit intersection and
`bit_count`; equality one is retained. Loops follow frozen eligible order,
while set iteration changes discovery order only. There is no score or tie
survivor.

## Four obligations and composition

1. **Initialization:** one full root loop is a connected incidence tree.
2. **Expansion closure:** every unused eligible loop is tested. If it shares
   exactly one existing class, adding its loop vertex, five incident edges,
   and four new class vertices preserves connected acyclicity.
3. **Prune preservation:** zero shared classes gives a disconnected
   component. If `k>1` classes are shared, the addition has five edges but
   only `1+(5-k)` new vertices, creating cycle rank `k-1`; it cannot be a
   tree. Thus every rejected proposal violates the declared full-tree
   invariant.
4. **Acceptance:** every legal parent-child loop attachment is inserted with
   the union of both complete masks.

The prior used-loop gate supplies a genuinely new loop. The following exact
state dedup preserves the resulting complete carrier, so the invariant holds
under the actual production order.
