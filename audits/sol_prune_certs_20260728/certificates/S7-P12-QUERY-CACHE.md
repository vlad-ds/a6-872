# PRUNE CERTIFICATE — S7-P12-QUERY-CACHE

**Verdict:** CERTIFIED  
**Category:** SUB  
**Cell/branch:** S7 full/full query memoization.

## Site and predicate

`s7_full_search.cpp:19-40`. Reuse a cached vector only on exact `Key4=(case_index,region_index,a,b,type)` equality. Hash collisions are resolved by `operator==`, which reads all five fields. Cache is cleared after each normalized H job at lines 122–123.

## Carrier schema and downstream reads

Incoming query key plus immutable `cases`, `cats`, and weight table. Cached values are complete `Rec` vectors or `(Rec,unknown_start)` vectors. Downstream reads every record endpoint/mask and unknown start.

## Corrected-schema proof

Initialization occurs after catalogs/cases become immutable. The query result is a pure function of all key fields and immutable data. The same-site dominator is the final-kept first result for the identical key; equality includes every downstream-relevant parameter. Expansion and acceptance consume identical vectors. Cache clearing cannot merge jobs.

**Four obligations:** initialization follows data freeze; expansion closure
computes the complete pure result once; prune preservation uses the final-kept
identical-key value; acceptance receives an identical vector.

## Evidence

Source-level field dependency audit of all four query functions confirms no hidden mutable input. Actual S7 Reg arity is 0/1, but key correctness does not rely on that fact.
