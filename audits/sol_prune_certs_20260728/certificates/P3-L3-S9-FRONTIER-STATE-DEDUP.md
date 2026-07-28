# PRUNE CERTIFICATE — P3-L3-S9-FRONTIER-STATE-DEDUP

**Verdict:** CERTIFIED  
**Category:** SUB  
**Scope:** `cellclass:d4-l3-s9`

## Exact program point

`solb/solb4_l3_s9_engine.py::expand_full_trees`, `next_level` construction
at lines 560 and 568–575, source SHA-256
`d2a078552289a00d699e242354175e78120713904b1446ca2c31560915daabf2`.
Insertion into `set[tuple[int,int]]` drops a state exactly when an equal
`(selected_loops,selected_classes)` pair is already present.

## Full incoming carrier and downstream reads

The carrier is
`(eligible,root_loop,required_loop,loop_class_masks,size,
selected_loops,selected_classes,next_level)` plus the generating history.
The retained key contains every semantic state field; immutable function
inputs are shared across the site. Downstream expansion reads both masks.
Downstream output and `exact_r2:785–805` read the loop mask and size, rebuild
all selected incidences, and never read the generating history.

## Predicate, order, ties, and dominator

Equality is Python integer-pair equality; there is no hash-only comparison.
The set's retained equal tuple is final-kept at this same site. It is not
chosen by score, and equal values have no observable tie. Parent-frontier,
eligible-loop, and set iteration orders can change which equal construction
arrives first but not the retained value or continuation language.

## Four obligations and composition

1. **Initialization:** every legal parent/loop proposal constructs its full
   successor pair before insertion.
2. **Expansion closure:** equal pairs under the shared immutable inputs have
   exactly the same unused-loop tests, overlap predicates, and successors.
3. **Prune preservation:** the final-kept equal pair has the identical
   continuation and emitted-component language as every discarded history.
4. **Acceptance:** required-loop membership, size grouping, incidence
   reconstruction, and metric-cover generation are pure functions of the
   retained state and depth.

Earlier invariant gates ensure all incoming successors are valid trees;
dedup preserves those invariants. Later cap and output gates read no field
lost by this substitution.
