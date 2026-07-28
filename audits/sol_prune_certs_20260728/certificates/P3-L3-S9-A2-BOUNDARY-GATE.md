# PRUNE CERTIFICATE — P3-L3-S9-A2-BOUNDARY-GATE

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Scope:** l3 s9

- Source/function: `solb4_l3_s9_engine.py::enumerate_r1`
- Lines: 419–432
- Carrier: disjoint `r0,r1`, weight-three physical `a2`, and its class/loop
  IDs
- Predicate: reject when the second boundary class or loop is already used

The anomalous second path must begin at the selected incidence `(class2,loop2)`.
Clean-side use makes disjoint support impossible and cannot be refunded.

## Four program-point obligations

1. **Initialization:** every weight-three `a2` from `W3S[r1.exit]` is tried.
2. **Expansion closure:** every free incidence reaches every `r2`.
3. **Prune preservation:** a conflict has empty exact-kernel language.
4. **Acceptance:** retained `a2` and masks are stored in `Candidate`.

No tie exists; iteration order changes counts only. Expected R1 census is
finite regression evidence.
