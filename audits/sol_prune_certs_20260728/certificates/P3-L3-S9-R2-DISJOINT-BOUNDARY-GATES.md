# PRUNE CERTIFICATE — P3-L3-S9-R2-DISJOINT-BOUNDARY-GATES

**Verdict:** CERTIFIED  
**Category:** INV / DIRECT  
**Scope:** l3 s9

- Source/function: `solb4_l3_s9_engine.py::enumerate_r1`
- Lines: 435–448
- Carrier: complete `r0,r1,r2,a2` tuple with full class/loop masks
- Predicates: reject `r2` intersection with prior clean components and reject
  final clean use of either mandatory boundary class

All masks are full and are later copied into `Candidate`. Distinct clean
incidence components and the anomalous component must be vertex-disjoint; no
later exact kernel can remove an existing clean vertex.

## Four program-point obligations

1. **Initialization:** every complete `r2` is tried.
2. **Expansion closure:** every fully disjoint tuple reaches the omission-cost
   bound.
3. **Prune preservation:** each rejected tuple has empty disjoint-component
   continuation language.
4. **Acceptance:** retained union masks are downstream reads that drive exact
   R2 eligibility.

There is no tie/order dependence. Exact census/histogram assertions provide
finite regression evidence; the vertex-disjointness invariant is universal.
