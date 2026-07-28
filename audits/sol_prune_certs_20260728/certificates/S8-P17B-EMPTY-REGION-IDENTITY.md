# PRUNE CERTIFICATE — S8-P17B-EMPTY-REGION-IDENTITY

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Cell/branch:** S8 full/full, all empty-region layouts.

## Site and predicate

`s8_full_search.cpp:24-40`. Empty outer pre/post regions emit one zero-mask `emptyRec`. Empty internal regions emit that identity exactly when the serialized direct boundary holds.

## Carrier schema and downstream reads

Incoming five ordered `Reg` values with `keys[]`, `wl,wr,direct`; identity `Rec` has sentinel endpoints and zero mask. Downstream treats the outer record only as mask identity and reads source/target plus `direct` for internal emptiness.

## Corrected-schema proof

Initialization preserves each positional empty slot. Expansion has a one-to-one empty-chain identity carrier; internal emptiness is possible exactly under its direct weight. The zero mask is neutral for every downstream union/disjointness read. Acceptance never dereferences an outer sentinel endpoint. Thus initialization, closure, preservation, and acceptance all hold.

**Four obligations:** initialization preserves position; expansion closure
creates one exact identity; prune preservation uses its neutral downstream
state; acceptance handles outer and internal identities as specified.

## Evidence

Exact geometry has 60 full/full layouts with one empty region—20 per word—and the frozen case file has 60 arity-0 regions. All are consumed by the exact full engine.
