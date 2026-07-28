# PRUNE CERTIFICATE — P4-R0-PORT-WEIGHT-GATE

**Verdict:** INSUFFICIENT — certification halted  
**Category:** DIRECT  
**Family status:** generic R0/R1 family STOPPED at
`P1-R0R1-COMPLETE-TYPE-GATE`

## Identity and state

- Source:
  `pro/r0r1/superperm_certificate_pipeline/r0_r1_obligations.py`
- Function: `evaluate_candidate`, lines 324–347
- Predicate: for every
  `PortCheck(source_exit,target_start,required_weight,label)`, reject when
  `design.weight(source_exit,target_start) != required_weight`
- Scope: every generic R0 candidate and every declared physical join

The full carrier is the complete `R0Candidate`: cell/beta, ordered clean
records, anomalies, port checks, and metadata. Downstream reads the conflict
status; surviving candidates proceed to all R1 support and ownership tests.
Checks run in tuple order and collect all mismatches. There is no tie.

## Incomplete corrected-schema proof

Exact metric equality is a literal acceptance condition when each declared
`PortCheck` is a complete list of physical joins. The predicate itself is
not a relaxation and uses both full endpoint permutations.

The family stopped before this audit established the initialization and
expansion obligations binding the producer's raw routes to a complete
`port_checks` tuple. Therefore the site is not certified as a composition:
an omitted join is indistinguishable from no required join. No independent
producer-universe check was run.

The terminal gate failure does not make this comparison arithmetically wrong,
but fail-stop leaves the corrected four-obligation certificate insufficient.
