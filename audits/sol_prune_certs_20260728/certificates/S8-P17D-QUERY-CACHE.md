# PRUNE CERTIFICATE — S8-P17D-QUERY-CACHE

**Verdict:** CERTIFIED  
**Category:** SUB  
**Cell/branch:** S8 full/full memoized queries.

## Site and predicate

`s8_full_search.cpp:19-40,121-123`. Reuse only exact `Key4=(case,region,a,b,type)` equality; the hash is not authoritative. Caches are cleared after each normalized H index.

## Carrier schema and downstream reads

Incoming exact key plus immutable cases/catalog/weight table. Values are full `Rec` vectors or `(Rec,start)` vectors. Downstream reads every endpoint, mask word, and unknown start.

## Corrected-schema proof

Catalog and case data are immutable before cache initialization. Each query is a pure function of all equality-key fields. The first computed value is a final-kept same-site dominator with identical downstream reads. Hash collisions cannot merge unequal keys. Clearing prevents cross-job aliasing. Acceptance therefore sees the same expansion.

**Four obligations:** initialization follows immutable-data load; expansion
closure computes the pure result; prune preservation uses the final-kept exact
key; acceptance receives identical values.

## Evidence

Source dependency audit of each query function finds no mutable input outside the key and immutable tables. Frozen full replay exercises all query types over all normalized cuts.
