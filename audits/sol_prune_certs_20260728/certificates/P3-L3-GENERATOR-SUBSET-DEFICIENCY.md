# PRUNE CERTIFICATE — P3-L3-GENERATOR-SUBSET-DEFICIENCY

**Verdict:** CERTIFIED  
**Category:** DIRECT / SUB  
**Scope:** l3 s5–s8 general generator

## Identity and predicate

- Source/functions: `general_kernel_generator.py::_subsets_for_loop`, lines
  119–135; `_bounds`, lines 138–143
- Predicate: enumerate every nonempty five-incidence subset whose deficiency
  is in inclusive `[lo,hi]`; full loops use `[0,0]`
- Memo key/value: `(loop_id,lo,hi)` to every
  `(class_mask,edge_mask,deficiency)`

These are the complete inputs and outputs read later by attachment, resource,
required-edge, final-record, and cover logic. No ordering tie exists.
The same-site carrier schema is the complete memo key and returned tuple.

## Obligations, composition, evidence

1. **Initialization:** all 31 nonempty bit subsets are examined.
2. **Expansion closure:** every interval-admissible subset is returned.
3. **Prune preservation:** outside-interval subsets violate an exact
   per-loop constraint; memo hits return an equal complete tuple.
4. **Acceptance:** emitted deficiency/masks are retained in the full state and
   rechecked at exact terminal acceptance.

Loop and bit order change only enumeration order. This composes with the
resource bound because the exact subset deficiency is used. The independent
bounded conformance receipt exercised full and bounded-deficiency loops with
zero edge-mask differences.
