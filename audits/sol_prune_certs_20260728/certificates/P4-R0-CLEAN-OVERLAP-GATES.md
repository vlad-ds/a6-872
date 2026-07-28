# PRUNE CERTIFICATE — P4-R0-CLEAN-OVERLAP-GATES

**Verdict:** INSUFFICIENT — certification halted  
**Category:** INV / DIRECT  
**Family status:** generic R0/R1 family STOPPED at
`P1-R0R1-COMPLETE-TYPE-GATE`

## Identity and state

- Source:
  `pro/r0r1/superperm_certificate_pipeline/r0_r1_obligations.py`
- Function: `_aggregate_clean`, lines 283–321
- Predicates: pairwise overlap of accumulated and next clean record's class,
  loop, incidence, or permutation mask, lines 287–316
- Scope: every `R0Candidate` consumed by `tool:r0r1-filter`

Incoming clean records contain
`record_id,class_mask,loop_mask,incidence_mask,permutation_mask,start,exit,
component_count,deficiency,metadata`. The aggregate carrier holds the four
union masks. Later R0/R1 checks read the class and loop unions; conflict
records preserve the complete original candidate and conflict witness.

Records are visited in stream order and clean-record tuple order. A candidate
is marked conflicting on any overlap; all four masks are still unioned so
additional diagnostics may be emitted. There is no tie or representative.

## Incomplete corrected-schema proof

The intended invariant is that distinct clean incidence components in a
simple path are disjoint in all four exact universes. The predicates are
literal intersections and do not use projected keys.

The four program-point obligations were not closed under the family's actual
producer schema and downstream acceptance after the terminal completeness
gate failed. In particular, this audit does not certify that every producer
sets each optional exact mask completely rather than using zero for unknown.
No finite checker was run for this site.

The local predicate appears necessary when all four masks are declared exact,
but the certificate remains insufficient by fail-stop policy and carries no
tier recommendation.
