# PRUNE CERTIFICATE — S8-P20-SHARD-COVER

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Cell/branch:** S8 full/full normalized H-cut partition.

## Site and predicate

`run_full_shards.py:2-12` forms half-open ranges `(i,min(i+25,720))`, runs each with `dh=dk=0`, rejects malformed/non-ZERO output, and aggregates FOUND with logical any.

## Carrier schema and downstream reads

Independent domain `hi in [0,720)`, shard range, complete case/catalog tables. Engine reads every `hi`, case, port, endpoint, and mask. Aggregator reads range, found flag, and all counters.

## Corrected-schema proof

Initialization declares `[0,720)`. Adjacent 25-wide half-open ranges cover it once, last capped at 720. Expansion searches every case for each assigned `hi`. No carrier is removed by scheduling. Any witness propagates; ZERO requires every shard result. Thread completion order is irrelevant because results preserve input order and aggregation is commutative.

**Four obligations:** initialization declares the independent domain; expansion
closure assigns every index and case; prune preservation is exact partition
coverage; acceptance propagates FOUND and requires all shard ZERO results.

## Evidence

`full_full_frozen_ledger.json`, `run_all.py:23-35`, and `verify_release.py:5-25` record complete sums: 486,000 configurations, 390,372,480 K orientations, zero visible routes.
