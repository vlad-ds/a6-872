# PRUNE CERTIFICATE — P1-L1S2-OPTION-DEDUP

**Verdict:** CERTIFIED  
**Category:** SUB  
**Owner/scope:** `cellclass:d4-l1s2j3-f1pp`, owner beta-one DP

## Site and equality

`solb/l1_euler_dp_certificate_j3_cpp.cpp`,
`build_certificate_instance`, lines 168–194. Each local factor becomes:

```text
Option(extra, sorted multiset of encoded (source_port,target_port) edges)
```

and is inserted into `std::set<Option>`. `Option` comparison is the exact
lexicographic pair `(extra,edges)` supplied by the shared certificate header.
The factor enumeration order is component order, `extra` ascending, then DFS
order; set order selects the final canonical list.

## Carrier and downstream reads

Incoming retains full local factor blocks and obligations. At this program
point obligations have already been enforced; downstream DP reads only
`extra` and the multiset of exposed port edges. It never reads internal arc
IDs, block construction order, or factor history.

## Four obligations

1. Initialization: every emitted local factor is converted.
2. Expansion: conversion retains every field the DP reads.
3. Prune: a removed option is exactly equal in `(extra,edge multiset)` to the
   final-kept same-site set member and therefore has identical successors
   from every DP state.
4. Acceptance: replacing either option by the kept one leaves the component
   choice, resource use, residual edges, and terminal language unchanged.

This is exact tuple equality, not hash equality.
