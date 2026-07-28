# PRUNE CERTIFICATE — P3-L3-S9-R0-BOUNDARY-GATE

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Scope:** l3 s9

- Source/function: `solb4_l3_s9_engine.py::enumerate_r1`
- Lines: 391–398
- Carrier: complete `r0` chain record with `union,loopset,start,exit,chain`
- Predicate: reject when `r0` uses mandatory first boundary class `C1` or loop
  `L1`

Downstream anomalous support requires both vertices free; neither can be
restored by later chains. There is no tie.

1. **Initialization:** every `chain_before` record is iterated.
2. **Expansion closure:** every compatible record reaches all `r1` choices.
3. **Prune preservation:** conflicting records have empty disjoint-component
   language.
4. **Acceptance:** masks are retained in the final candidate.

Record order affects counters only. Exact production census checks are finite
regression evidence; the direct disjointness implication is the proof.

