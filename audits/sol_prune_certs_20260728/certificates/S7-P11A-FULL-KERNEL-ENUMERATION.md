# PRUNE CERTIFICATE — S7-P11A-FULL-KERNEL-ENUMERATION

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Cell/branch:** S7 beta-0 full/full.

## Site and predicate

`s7_full_search.cpp`, `kernels`, lines 42–51, and dispatch lines 121–123. With deficiency zero, for a fixed first state, enumerate every `z2=0..719` and construct the exact two-cut ports `((first,z2),(tau2(z2),tau2inv(first)))`. Nonzero-deficiency alternatives are not used by this full/full engine.

## Carrier schema and downstream reads

Incoming first permutation and deficiency. Output `Ports{pair<uint16,uint16>[2]}`. Downstream reads all four endpoints for boundary queries and mandatory-loop/class masks.

## Corrected-schema proof

Initialization fixes first H only through certified O7 normalization. Expansion visits the full 720-element second-cut universe without filtering or deduplication. Prune preservation is direct completeness of the exact full-component port theorem. Acceptance reads the constructed ports unchanged. Numeric iteration order has no semantic role.

## Evidence

The independent universe is all 720 permutations. `fullfull_shards.csv` and `verify_release.py:13-19` certify the normalized H cut cover; engine counters report every oriented K port trial and zero visible route.

