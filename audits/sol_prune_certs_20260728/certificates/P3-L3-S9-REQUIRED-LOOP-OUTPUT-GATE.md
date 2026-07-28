# PRUNE CERTIFICATE — P3-L3-S9-REQUIRED-LOOP-OUTPUT-GATE

**Verdict:** CERTIFIED  
**Category:** DIRECT / INV  
**Scope:** `cellclass:d4-l3-s9`

## Exact program point

`solb/solb4_l3_s9_engine.py::expand_full_trees`, lines 547–556,
source SHA-256
`d2a078552289a00d699e242354175e78120713904b1446ca2c31560915daabf2`.
At each size it emits a loop mask iff
`(loop_mask >> required_loop) & 1`; an empty qualifying tuple is not appended.

## Full incoming carrier and downstream reads

The carrier is the immutable
`(eligible,root_loop,required_loop,loop_class_masks,max_loops)` plus
`(size,levels)`, where every level member is the exact pair
`(selected_loops,selected_classes)`. The emitted carrier is
`(size,selected_loops)`. `exact_r2:785–805` reads the size and every loop bit,
reconstructs every selected incidence, and sends it to the two-path metric
consumer; census fields also read the exact number at each size.

## Predicate, order, and ties

The predicate is a single required-loop bit test. Qualifying masks are sorted
as integers for deterministic output. No equality class is collapsed and no
score/tie exists. Importantly, nonqualifying states remain in `levels` and
are expanded at lines 560–575; only their current-depth output is omitted.

## Four obligations and composition

1. **Initialization:** the certified eligibility gate admits the root state
   with the required loop available.
2. **Expansion closure:** every nonqualifying prefix continues to the next
   level, so a later attachment of the required loop remains reachable.
3. **Prune preservation:** at this exact depth, a component missing the
   required loop cannot realize the candidate's required second component
   start and has empty acceptance language.
4. **Acceptance:** every state containing the required loop is emitted with
   its full loop mask and size before any depth transition.

This output filter precedes the cap check at the same depth, so size-ten
equality is retained. It composes with later metric-cover gates because those
read only emitted complete loop masks.
