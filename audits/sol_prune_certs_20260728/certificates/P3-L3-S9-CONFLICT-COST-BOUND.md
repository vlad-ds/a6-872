# PRUNE CERTIFICATE — P3-L3-S9-CONFLICT-COST-BOUND

**Verdict:** CERTIFIED  
**Category:** BND  
**Scope:** `cellclass:d4-l3-s9`

## Identity and predicate

- Source/function: `solb/solb4_l3_s9_engine.py::enumerate_r1`
- Lines: 442–455
- Bound implementation:
  `pro/r0r1/superperm_certificate_pipeline/arbitrary_port_support_search.py::
  conflict_cost`, lines 38–46
- Predicate: retain only `conflict_cost(clean_classes,clean_loops,loop2)<=d_A`

The carrier schema is the complete clean tuple, its class/loop unions,
boundary loop, exact `d_A`, and computed cost.

The caller has already proved both mandatory boundary-start classes free.
`conflict_cost` uses the set `{L1,loop2}`, so coincident boundary loops are not
double counted. A boundary loop already used by a clean component is
impossible; otherwise every clean class in its full support forces one omitted
anomalous incidence.

## Bound and obligations

Deficiency is the number of omitted loop incidences, is nonnegative, and has
no refund. Therefore the summed conflicts are a universal lower bound on
total exact `d_A`. Strict `>` rejects; equality survives.

1. **Initialization:** cost is computed after the complete clean tuple is
   formed.
2. **Expansion closure:** every tuple within budget becomes a full Candidate.
3. **Prune preservation:** an over-budget tuple has empty exact-kernel
   completion language.
4. **Acceptance:** s9 R2 is the `d_A=0` full-loop case and independently
   enforces complete support disjointness.

Candidate order cannot affect the integer bound. The exact expected
cost histograms at lines 492–497 are production regression evidence; no
independent conformance receipt covers this engine bound.
