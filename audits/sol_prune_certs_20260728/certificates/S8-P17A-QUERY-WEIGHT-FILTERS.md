# PRUNE CERTIFICATE — S8-P17A-QUERY-WEIGHT-FILTERS

**Verdict:** CERTIFIED  
**Category:** INV  
**Cell/branch:** S8 `(2,2,8,2,2,0)`, beta-0 full/full.

## Site and predicate

`s8_full_search.cpp:24-40`. Query filters require exact serialized left/right weights, exact internal `wt==4` for a two-record region, record-mask disjointness, and for an empty internal region exact `wt(source,target)==direct`. Unknown starts enumerate all `0..719`.

## Carrier schema and downstream reads

`Case{dh,dk,pat,Reg[5]}`, `Reg{keys[],wl,wr,direct}`, `Rec{s,e,Mask{c0,c1,l0,l1,l2}}`, source/target, and immutable weight table. Downstream reads every Reg field, record endpoint and mask word, and returned unknown start.

## Corrected-schema proof

Initialization preserves the serialized fields. Expansion applies each predicate only when its endpoint is known and enumerates every unknown endpoint. Existing boundary weights and mask collisions are immutable/monotone under completion. Rejected records cannot satisfy final path acceptance. Catalog order is not used in the proof.

**Four obligations:** initialization retains the complete schema; expansion
closure enumerates unknown endpoints; prune preservation uses immutable weights
and monotone masks; acceptance requires every tested predicate.

## Evidence

Independent parse of `s8_cases.txt`: 705 valid cases, 60 empty and 3,465 one-record regions, none larger. `full_full_frozen_ledger.json` records zero visible routes over the complete normalized domain.
