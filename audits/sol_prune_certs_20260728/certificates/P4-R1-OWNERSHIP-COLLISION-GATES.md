# PRUNE CERTIFICATE — P4-R1-OWNERSHIP-COLLISION-GATES

**Verdict:** INSUFFICIENT — certification halted  
**Category:** INV  
**Family status:** generic R0/R1 family STOPPED at
`P1-R0R1-COMPLETE-TYPE-GATE`

## Identity and exact predicates

- Source:
  `pro/r0r1/superperm_certificate_pipeline/r0_r1_obligations.py`
- Function: `evaluate_candidate`, lines 419–457
- Predicates: reject on any clean/anomaly loop collision,
  clean/anomaly class collision, cross-anomaly loop collision, or
  cross-anomaly class collision

The incoming state is the complete candidate plus the clean aggregate masks
and each prepared anomaly's boundary/full-loop sets, owned class/loop masks,
and mandatory incidences. Downstream omega pricing reads all surviving
ownership masks; residual serialization preserves the full candidate and
omega map.

Prepared anomalies are visited in tuple order and cross pairs in increasing
index order. Only the first bit of an intersection is selected for the
diagnostic witness; the keep/drop decision is the full nonempty
intersection. No representative or tie affects semantics.

## Incomplete corrected-schema proof

The intended invariant is disjoint incidence-component vertex ownership
between every pair of distinct components. It is necessary for an exact
ownership carrier.

The family stopped before the audit proved that every earlier SUB or
relaxation replacement preserves exact ownership semantics for every
provider. That interaction is expressly required by the corrected INV
schema. No independent full-provider check was run, so this certificate is
insufficient and recommends no tier credit.
