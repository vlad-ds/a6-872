# PRUNE CERTIFICATE — P3-L3-S9-R01-DISJOINTNESS

**Verdict:** CERTIFIED  
**Category:** INV  
**Scope:** l3 s9

- Source/function: `solb4_l3_s9_engine.py::enumerate_r1`
- Lines: 400–407
- Carrier: complete `r0,r1` chain records
- Predicate: reject a shared selected class or loop vertex

Distinct clean incidence components must be vertex-disjoint. Full class and
loop masks are present and later unioned; no future choice can separate an
existing intersection.

## Four program-point obligations

1. **Initialization:** every `r0,r1` pair is tried.
2. **Expansion closure:** every disjoint pair reaches chronological and
   second-start expansion.
3. **Prune preservation:** intersecting pairs have empty valid continuation
   language.
4. **Acceptance:** retained masks are copied into the full candidate and are
   downstream reads of exact R2.

Nested-loop order is semantic-free. The checked R1 census is finite regression
evidence, not an independent conformance receipt.
