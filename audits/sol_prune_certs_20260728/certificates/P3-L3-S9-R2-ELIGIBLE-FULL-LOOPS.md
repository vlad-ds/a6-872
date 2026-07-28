# PRUNE CERTIFICATE — P3-L3-S9-R2-ELIGIBLE-FULL-LOOPS

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Scope:** l3 s9 exact R2

## Identity and predicate

- Source/function: `solb/solb4_l3_s9_engine.py::exact_r2`
- Lines: 753–763
- Carrier schema: complete Candidate clean `class_mask,loop_mask` and proposed
  full loop with its immutable five-class support
- Predicate: retain a loop iff it is not a clean loop and its entire full
  support avoids all clean classes

The d_A=0 s9 R2 sector makes every anomalous loop full. Therefore any clean
loop or any full-support class conflict violates exact vertex disjointness.
There is no tie and equality/order is irrelevant.

## Four program-point obligations

1. **Initialization:** all 144 loop IDs are examined.
2. **Expansion closure:** every support-disjoint full loop enters the exact
   tree expansion.
3. **Prune preservation:** every rejected loop has empty disjoint full-kernel
   language.
4. **Acceptance:** the resulting eligible tuple is a downstream structural
   cache coordinate and exact expansion input.

Candidate order changes only cache hits. Eligible-count histograms are finite
production evidence; no independent receipt covers this engine-level gate.

