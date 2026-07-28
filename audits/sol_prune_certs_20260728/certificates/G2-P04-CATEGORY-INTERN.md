# PRUNE CERTIFICATE — G2-P04-CATEGORY-INTERN

**Verdict:** CERTIFIED  
**Category:** SUB  
**Scope:** S7 `build_s7_all_data.py`; S8 `make_clean_catalog.py`.

## Site and predicate

S7 lines 11–22 and 25–45; S8 lines 6–41. Category keys are interned by exact tuple `(B,L,mode)`. Repeated keys reuse one category ID; no case or record is dropped.

## Carrier schema and downstream reads

Incoming key plus complete `all_records((B,L),mode)` and positional case references. S7/S8 binary consumers read category header `(B,L,mode,n)` and every record `(s,e,c0,c1,l0,l1,l2)`; case consumers read all five ordered region references and boundary weights.

## Corrected-schema proof

Initialization creates the key from exact semantic fields. Expansion writes one complete record vector per unique key and rewrites every occurrence to that ID. Same-key occurrences are exact semantic substitutes and the representative is final-kept. Acceptance sees the same immutable vector. Sorting keys changes IDs only and occurs before cases are serialized.

**Four obligations:** initialization computes the full key; expansion closure
rewrites every occurrence; prune preservation is exact final-kept category
identity; acceptance dereferences the same immutable record vector.

## Evidence

Independent frozen parse found S7 43 categories/2,988 cases and S8 27 categories/705 cases, with valid references and actual per-region arity only 0 or 1. Catalogue and case files are included in the S7/S8 archives.
