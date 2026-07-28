# PRUNE CERTIFICATE — S7-P11B-FULL-SUPPORT-DISJOINT

**Verdict:** CERTIFIED  
**Category:** INV  
**Cell/branch:** S7 beta-0 full/full.

## Site and predicate

`s7_full_search.cpp:54-57,74-113`. `obligations/full_ob_mask` unions each distinct boundary loop's full five-class support and loop bit. Search rejects whenever clean masks, H support, K support, or a newly added record intersect through `disj`.

## Carrier schema and downstream reads

Incoming H/K exact ports, `used` clean mask, `forbid` full-support mask, candidate `Rec.m`, and loop/class tables. Downstream reads every port start and all five mask words; endpoints are retained for chronological queries.

## Corrected-schema proof

Initialization derives exact mandatory support from port-start loops. Each expansion unions all newly owned clean support before recursion. Ownership is monotone; a present class/loop collision cannot be repaired by a completion. Rejection therefore preserves every completion, and acceptance requires pairwise-disjoint components. The check occurs after exact query generation and before recursion.

**Four obligations:** initialization installs all mandatory support; expansion
closure unions every record; prune preservation is monotone collision
invariance; acceptance requires pairwise-disjoint ownership.

## Evidence

Independent incidence universe has 144 loops and exactly five classes per loop. S7 frozen full/full sums report zero complete visible routes over 1,148,964,480 oriented K-port trials.
