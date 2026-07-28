# PRUNE CERTIFICATE — P3-L3-S10-SUPPORT-CANDIDATE-COST-GATE

**Verdict:** CERTIFIED  
**Category:** BND / DIRECT  
**Scope:** `cellclass:d4-l3-support`, s10 d1 candidate production

## Identity

- Source/function:
  `pro/r0r1/superperm_certificate_pipeline/arbitrary_port_support_collect.py::
  collect`
- Lines: 11–33
- Bound implementation:
  `arbitrary_port_support_search.py::conflict_cost`, lines 38–46

The full retained row is `(layout,r0,r1,r2,a2,cost)`; each chain record
contains complete class/loop support, starts, exits, and chain identity.
That full row is the carrier schema.
Preceding predicates enforce pairwise clean disjointness and free mandatory
start classes/loops. The cost gate retains exactly `cost<=d_A`.

`conflict_cost` counts, once per distinct boundary loop, every full-loop
incidence already occupied by a clean class; each must be omitted. An already
clean boundary loop is impossible. Deficiency is nonnegative with no refund,
so `cost>d_A` cannot complete. Equality is retained.

## Four obligations

1. **Initialization:** every layout, complete clean tuple, and weight-three
   second start is iterated.
2. **Expansion closure:** all disjoint tuples within the bound are serialized
   with every future-read field.
3. **Prune preservation:** over-budget or structural-conflict tuples have
   empty exact one-hole language.
4. **Acceptance:** all 5,300 retained rows enter the exact one-hole search.

Nested-loop order affects row order only. The 5,300-row count is deterministic
production evidence, not an independent conformance receipt.
