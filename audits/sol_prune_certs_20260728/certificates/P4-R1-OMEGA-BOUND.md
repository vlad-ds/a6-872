# PRUNE CERTIFICATE — P4-R1-OMEGA-BOUND

**Verdict:** INSUFFICIENT — certification halted  
**Category:** BND  
**Family status:** generic R0/R1 family STOPPED at
`P1-R0R1-COMPLETE-TYPE-GATE`

## Identity and exact predicate

- Source:
  `pro/r0r1/superperm_certificate_pipeline/r0_r1_obligations.py`
- Function: `evaluate_candidate`, lines 459–489
- Predicate: for each anomaly, form all boundary incidences whose class is
  owned by a clean or other anomalous component and which are not mandatory;
  let their set cardinality be `omega`; reject when
  `omega > deficiency_budget`

The carrier includes every prepared anomaly ownership/mandatory set, clean
class ownership, boundary-loop IDs, immutable loop-class supports, and exact
deficiency budget. Downstream reads `omega_by_color`, the full candidate, and
the conflict/residual choice. Equality is retained. Sets remove duplicate
incidences when boundary loop IDs coincide; anomaly and loop iteration order
affects only sample diagnostics.

## Incomplete corrected-schema proof

The intended universal bound is that every forbidden selected boundary
incidence must be omitted, omission units are distinct incidence pairs,
deficiency is a global cap, and no completion can refund one. The code's
strict comparison matches that intended theorem.

The family stopped before the audit established the exact incoming ownership
invariant for every provider and every earlier replacement carrier. In
particular, optional unknown support fields and cross-colour relaxations
require provider-specific conformance. No independent complete-provider
universe was checked.

The arithmetic predicate is plausible but the BND obligations are not closed;
the site remains insufficient and carries no tier recommendation.
