# PRUNE CERTIFICATE — P3-L3-S9-R2-CACHES

**Verdict:** CERTIFIED  
**Category:** SUB  
**Scope:** `cellclass:d4-l3-s9`

## Identity

- Source/function: `solb/solb4_l3_s9_engine.py::exact_r2`
- Structural cache: lines 718–720 and 753–788
- Cover cache: lines 721 and 796–807

The predicates are exact key equality. The same-site carrier schemas are each
complete key plus its complete cached expansion/cover value.

Structural key is `(allowed_classes,eligible,loop2)`. The expansion also reads
the global fixed root and immutable loop-support table. Candidate clean-loop
effects are fully projected into `eligible`; `allowed_classes` is redundant
over-separation. Physical starts, ports, chain IDs, and identity are not read
by expansion.

Cover key is `selected_loops`. Because all selected loops are full, that mask
uniquely determines every selected incidence edge. Cached values retain every
full path record.

## Four obligations

1. **Initialization:** each miss runs the complete certified expansion or
   metric enumerator.
2. **Expansion closure:** equal keys induce identical legal state languages.
3. **Prune preservation:** hits reuse equal complete outputs, not summaries
   missing future-read fields.
4. **Acceptance:** candidate-specific starts and ports are applied after both
   lookups.

First-candidate order changes only cache statistics. The corrected structural
key removes no dependency; the extra `allowed_classes` coordinate can only
reduce reuse. No independent finite cache receipt is claimed.
