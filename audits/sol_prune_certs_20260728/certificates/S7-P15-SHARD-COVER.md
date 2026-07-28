# PRUNE CERTIFICATE — S7-P15-SHARD-COVER

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Cell/branch:** S7 full/full normalized-cut partition.

## Site and predicate

`run_all.py:13-17` constructs half-open ranges `(i,min(i+10,720))`. Frozen production uses variable-width rows audited by `verify_release.py:13-19`, which expands every half-open range and requires `sorted(seen)==range(720)` and `len(seen)==720`.

## Carrier schema and downstream reads

Incoming normalized H cut index `hi in [0,720)`, exact case universe, and shard `[start,end)`. Engine reads `hi`, every case, and all catalog fields. Aggregator reads all shard counters and output status.

## Corrected-schema proof

Initialization defines the independent domain `[0,720)`. Expansion assigns each `hi` to exactly one shard. No index is pruned; the partition check proves coverage and uniqueness. Acceptance/FOUND propagates nonzero immediately, while ZERO requires every shard. Shard execution order is irrelevant.

**Four obligations:** initialization declares the full domain; expansion
closure assigns every index once; prune preservation is exact half-open
partition equality; acceptance propagates FOUND and requires all shards for
ZERO.

## Evidence

S7 `fullfull_shards.csv` plus `verify_release.py:13-19`; 720 unique indices and aggregate counters match `expected_output.json`.
