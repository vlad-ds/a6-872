# PRUNE CERTIFICATE — G2-P08B-REVERSAL-BRANCH-MAP

**Verdict:** CERTIFIED  
**Category:** DIRECT (O7 symmetry quotient)  
**Scope:** S7/S8 deficient/full chronological-word dispatch.

## Site and predicate

`verify_reversal.py:45-66`. Reverse the word, normalize its first colour to H, and rename the full-colour tag. Deficient/full `HHKK` and `HKHK` map to already searched full/deficient branches. `HKKH` remains deficient-first and is not pruned; it is sent to a direct engine.

## Carrier schema and downstream reads

Incoming `(word, full-colour tag, deficiency labels, reversed five-slot layout)`. Downstream dispatch reads normalized word and full tag; search reads all slot positions.

## Corrected-schema proof

Initialization retains the tag during renaming. Expansion reverses chronological slots with the path. Prune preservation uses G2-P08A plus the explicit word/tag map. Acceptance is preserved by anti-isometry. The fixed `HKKH` orbit is not incorrectly identified with full-first and has direct coverage.

## Evidence

Independent six-word enumeration and the assertions at lines 57–66 verify the complete map. S7/S8 `reversal_output.json` records all three normalized cases.

