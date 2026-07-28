# PRUNE CERTIFICATE — P3-L3-S11-PARTIAL-CONFLICT-BOUND

**Verdict:** CERTIFIED  
**Category:** BND  
**Scope:** `cellclass:d4-l3-support`, s11 d1/d2

## Identity and carrier

- Source/function:
  `pro/r0r1/superperm_certificate_pipeline/s11_arbitrary_port_zero.py::run`
- Lines: 10–30
- Bound: `arbitrary_port_support_search.py::conflict_cost`, lines 38–46

The partial carrier contains layout, complete `r0,r1`, their class/loop
unions, and second boundary start `a2`. The not-yet-selected `r2` can only add
clean classes and loops.

## Predicate and proof

The site counts a carrier feasible only if its current mandatory boundary
omission cost is `<=d_A`; the finite run finds zero. Adding `r2` cannot remove
a clean class, free a clean loop, or refund a forced omission. Thus
`conflict_cost` is monotone nondecreasing under every future completion.
Equality is retained.

## Four obligations

1. **Initialization:** all complete layouts and `r0,r1,a2` choices are
   enumerated.
2. **Expansion closure:** any possible `r2` extends one of those partial
   carriers.
3. **Prune preservation:** because no partial carrier is within budget, every
   completion is over budget.
4. **Acceptance:** exact anomalous deficiency equals `d_A`, so no over-budget
   completion can accept.

Enumeration order affects counters only. The asserted zero
`a2_support_feasible` count is deterministic finite evidence, not an
independent conformance receipt.

