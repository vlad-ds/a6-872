# PRUNE CERTIFICATE — S8-P18A-CLEAN-FULL-DISJOINT

**Verdict:** CERTIFIED  
**Category:** INV  
**Cell/branch:** S8 full/one-hole and direct HKKH one-hole/full.

## Site and predicate

`full_onehole_relax.py:22-27,57-93` and `onehole_full_hkkh_relax.py` same lines. `disjm(cm,lm,r)` rejects exactly when the new record's class union or loop set intersects accumulated clean or mandatory full support. Full-port construction enumerates every second cut.

## Carrier schema and downstream reads

Chain record `{start,exit,union,loopset}`, accumulated clean `(cm,lm)`, exact full ports and `(fullcm,fulllm)`, pattern, layout, and current position. Downstream reads all four record fields and all port endpoints/masks.

## Corrected-schema proof

Initialization starts from exact full support and no clean ownership. Expansion tests then unions each complete clean record. Ownership is monotone; an overlap cannot be repaired. Acceptance requires disjoint components. Full ports are enumerated, not pruned. DFS order is chronological and does not affect the invariant.

**Four obligations:** initialization is exact full support; expansion closure
adds every clean record; prune preservation is monotone class/loop collision;
acceptance requires component disjointness.

## Evidence

S8 frozen outputs cover all 15 full/one-hole layouts and all 5 direct HKKH layouts; no exact component-size restriction is imposed.
