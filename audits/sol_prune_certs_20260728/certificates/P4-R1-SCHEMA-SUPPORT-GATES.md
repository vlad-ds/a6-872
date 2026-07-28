# PRUNE CERTIFICATE — P4-R1-SCHEMA-SUPPORT-GATES

**Verdict:** INSUFFICIENT — certification halted  
**Category:** DIRECT / INV  
**Family status:** generic R0/R1 family STOPPED at
`P1-R0R1-COMPLETE-TYPE-GATE`

## Identity and exact predicates

- Source:
  `pro/r0r1/superperm_certificate_pipeline/r0_r1_obligations.py`
- Function: `evaluate_candidate`, lines 349–417
- Scope: every `AnomalyObligation` in a surviving R0 candidate

The site rejects or conflicts on:

- duplicate anomaly colour;
- a full boundary loop absent from `boundary_loop_ids`;
- a boundary loop outside a nonzero declared complete `known_loop_mask`;
- a block start whose design-derived loop is absent from boundary loops;
- a mandatory class or loop outside a corresponding nonzero known-support
  mask.

The carrier contains colour, deficiency budget, chronological block starts,
boundary/full-loop IDs, explicit mandatory incidences, known class/loop
masks, and metadata. The site derives complete mandatory class/loop masks.
All derived ownership and mandatory sets are read by later clean/anomaly
collision tests and the omega bound.

Anomalies are visited in tuple order; sets are normalized by sorted identity.
Conflicts do not short-circuit preparation. There is no winning
representative or tie.

## Incomplete corrected-schema proof

Each predicate is a literal schema consistency condition if nonzero known
masks mean complete support exactly as documented. However the family stopped
before initialization, replacement preservation, and acceptance were
established for every provider. Zero has dual use as “unknown,” so the proof
must be provider-aware.

No independent provider universe or malformed-record boundary suite was run.
The local gates are therefore inventoried but not certified and receive no
tier consequence.
