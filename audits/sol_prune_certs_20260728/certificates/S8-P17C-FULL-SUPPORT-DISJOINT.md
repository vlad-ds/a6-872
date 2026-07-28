# PRUNE CERTIFICATE — S8-P17C-FULL-SUPPORT-DISJOINT

**Verdict:** CERTIFIED  
**Category:** INV  
**Cell/branch:** S8 full/full.

## Site and predicate

`s8_full_search.cpp:54-57,74-113`. For each full component, union the full five-class support and loop bit of every distinct physical block-start loop. Reject any overlap among clean records, H support, K support, or a new record.

## Carrier schema and downstream reads

Exact H/K `Ports`, immutable `ploop/pclass/lclass`, `used` and `forbid` masks, and candidate record. Downstream reads all port endpoints and every class/loop mask word.

## Corrected-schema proof

Initialization computes mandatory support from exact ports. Expansion monotonically unions clean ownership. Any existing class/loop collision is permanent and violates component disjointness for every completion. Acceptance requires the same disjoint ownership. Predicate order after query generation and before recursion preserves all carriers satisfying the incoming invariant.

**Four obligations:** initialization installs exact full support; expansion
closure unions every record; prune preservation is monotone ownership
collision; acceptance requires disjoint ownership.

## Evidence

Independent incidence construction verifies 144 loops, five classes per loop, and 720 flags. S8 full ledger covers 390,372,480 oriented K-port trials and zero visible routes.
