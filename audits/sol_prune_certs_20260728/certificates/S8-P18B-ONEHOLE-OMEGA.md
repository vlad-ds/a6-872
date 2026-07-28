# PRUNE CERTIFICATE — S8-P18B-ONEHOLE-OMEGA

**Verdict:** CERTIFIED  
**Category:** INV  
**Cell/branch:** S8 transfer-free one-hole anomaly.

## Site and predicate

`full_onehole_relax.py:29-41,53-93` and `onehole_full_hkkh_relax.py` same lines. Deduplicate boundary loops; reject if one is owned by clean/full support, if a mandatory start class is owned, or if `omega > 1`. Equality `omega==1` is kept. The predicate is rerun after every start or mask addition.

## Carrier schema and downstream reads

Chronological anomaly `starts[]`, their derived `(loop,class)` pairs, clean/full class and loop masks, and exact loop-class table. Downstream reads every start and both accumulated masks; arbitrary exits and hidden anomalous support are deliberately absent.

## Corrected-schema proof

Initialization checks the first normalized one-hole start when present. Expansion appends every exposed block start and unions clean masks before rechecking. Owned support and omega are monotone, so failure holds for every completion. Missing exits/support enlarge rather than shrink the frontier. Final acceptance calls the invariant. Same-loop starts correctly contribute one physical loop vertex.

**Four obligations:** initialization checks the initial start carrier; expansion
closure records every new start/mask; prune preservation is the strict monotone
omega invariant; acceptance reruns it at the final carrier.

## Evidence

All-permutation incidence construction verifies loop/class mapping. Frozen full-one-hole output has 15 zero layouts; direct HKKH has 5 and 6,497,280 full orientations.
