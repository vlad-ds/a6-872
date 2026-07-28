# PRUNE CERTIFICATE — G2-P01B-CHAIN-DISJOINT

**Verdict:** CERTIFIED  
**Category:** INV  
**Scope:** S7/S8 clean interval-macro chains in `cellclass:d4-l2j2-column`.

## Site and predicate

`five_hole_j1_obstruction.py:69-86` and `two_three_hole_maxsplit_obstruction.py:65-75`. Reject an extension iff its class support intersects the accumulated class support or its loop is already accumulated:

```text
used_classes & macro.support != empty  OR  macro.loop in used_loops
```

DFS/macro iteration order is immaterial.

## Carrier schema and downstream reads

Carrier: ordered macro path plus exact used-class and used-loop sets, spent budget, and current macro. Each macro supplies exact support and loop. Downstream reads path endpoints, union support, and loop set; no omitted field can distinguish two carriers at this site.

## Corrected-schema proof

Initialization records the first macro's full support and loop. Expansion unions the selected macro before recursion. Closure follows from simple-path component ownership: a clean component cannot reuse a class vertex or loop vertex. Prune preservation holds for every completion because union is monotone; later additions cannot remove an existing collision. Acceptance consumes only pairwise-disjoint class/loop records. Thus all four obligations—initialization, expansion closure, prune preservation, and acceptance—hold under the actual budget-then-disjointness order.

## Evidence

Independent all-permutation construction checks 120 classes, 144 loops, five classes per loop, and exact macro supports. Relevant frozen outputs are the S7/S8 `two_three_hole_maxsplit_obstruction_output.json` files.

