# PRUNE CERTIFICATE — S7-P10B-EMPTY-REGION-IDENTITY

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Cell/branch:** S7 full/full, including all 180 empty-region case entries.

## Site and predicate

`s7_full_search.cpp:24-40`. Empty outer pre/post regions return one `emptyRec()` identity. Empty internal regions return that identity iff the direct boundary has the serialized exact weight. Unlike the failed S5/S6 relaxation, no empty outer frontier is converted to an empty option vector.

## Carrier schema and downstream reads

Incoming ordered five-region case with each `Reg.keys` possibly empty and `wl,wr,direct`; identity record has sentinel endpoints and zero class/loop masks. Downstream uses outer identity only as a neutral mask; internal identity uses source/target and `direct`.

## Corrected-schema proof

Initialization retains positional emptiness. Expansion maps every empty outer fiber to one neutral carrier and every empty internal fiber to the exact direct-edge carrier. The identity changes no downstream mask. Prune preservation is bijective with the semantic empty chain. Acceptance reads no sentinel endpoint at an outer identity and sees the exact direct predicate internally.

## Evidence

Independent parse of `s7_all_cases.txt`: 180 arity-0 regions. For full/full there are 12 layouts for each `(word, single empty position)`, including both outer positions. Frozen full/full ledger covers all 2,475 cases for each normalized cut.

