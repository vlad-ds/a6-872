# PRUNE CERTIFICATE — P3-L3-S9-ELIGIBLE-ROOT-REQUIRED-GATE

**Verdict:** CERTIFIED  
**Category:** DIRECT / INV  
**Scope:** `cellclass:d4-l3-s9`

## Exact program point

`solb/solb4_l3_s9_engine.py::expand_full_trees`, lines 528–539,
source SHA-256
`d2a078552289a00d699e242354175e78120713904b1446ca2c31560915daabf2`.
The exact drop predicate is
`root_loop not in eligible or required_loop not in eligible`; it returns an
empty `StructuralExpansion`.

## Full incoming carrier and downstream reads

The complete carrier is
`(eligible,root_loop,required_loop,loop_class_masks,max_loops=10)`.
`eligible` is an ordered tuple of loop IDs permitted by the candidate's
class/loop complement; `loop_class_masks` gives every full support.
`exact_r2:775–805` reads all result fields: transition and per-depth counts,
then each `(size,selected_loops)` for edge reconstruction and metric covers.
An empty result contributes zero to each of those reads.

## Predicate, order, and ties

Membership is exact integer equality in `eligible`; the disjunction is
evaluated before the root frontier is initialized. Eligible-loop order is
irrelevant here. There is no score, representative preference, or tie.

## Four obligations and composition

1. **Initialization:** `exact_r2:753–773` constructs the complete eligible
   tuple and calls this function for every structural cache miss.
2. **Expansion closure:** later expansion may select only IDs in `eligible`;
   it cannot introduce either absent distinguished loop.
3. **Prune preservation:** every accepted component must contain both the
   fixed root and the required loop, so absence of either makes the
   continuation language empty.
4. **Acceptance:** the returned empty expansion is exactly the empty set read
   by the metric-cover consumer.

This gate runs before all frontier dedup, attachment, and cap sites. It
therefore establishes their incoming invariant that both distinguished loops
are available.
