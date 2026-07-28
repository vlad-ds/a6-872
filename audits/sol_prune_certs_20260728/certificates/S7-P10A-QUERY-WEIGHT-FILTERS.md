# PRUNE CERTIFICATE — S7-P10A-QUERY-WEIGHT-FILTERS

**Verdict:** CERTIFIED  
**Category:** INV  
**Cell/branch:** S7 `(2,2,7,3,2,0)`, beta 0, two full repeated components.

## Site and predicate

`s7_j2_x0_release/s7_full_search.cpp`, `query_pre/query_post/query_between/query_unknown`, lines 24–40. Nonempty region predicates require exact `wt==wl` and/or `wt==wr`; two-record regions additionally require exact internal `wt==4` and disjoint masks. Empty internal region requires `wt(source,target)==direct`. Loops enumerate immutable catalog order and all `a=0..719`.

## Carrier schema and downstream reads

`Case{dh,dk,pat,Reg[5]}`, `Reg{keys[],wl,wr,direct}`, `Rec{s,e,Mask{c0,c1,l0,l1,l2}}`, query source/target, and immutable weight table. Downstream reads every Reg boundary field, both record endpoints, all five mask words, and returned unknown start.

## Corrected-schema proof

Initialization loads exact serialized fields. Expansion tests the exact boundary at the program point where both endpoints are known; unknown endpoints are exhaustively enumerated. Weight and disjointness are preserved invariants for every later carrier because later regions cannot alter an existing boundary or owned mask. A rejected record cannot occur in an accepted path. Actual order only determines enumeration.

**Four obligations:** initialization retains the full case/record schema;
expansion closure enumerates every unknown endpoint; prune preservation follows
from immutable boundary weights and monotone ownership; acceptance requires all
tested boundaries and disjointness predicates.

## Evidence

`s7_all_cases.txt` independently parses as 2,988 cases, with region arity 0 or 1 only. `verify_release.py:13-24` checks the 720-state full/full range and zero visible routes.
