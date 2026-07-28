# PRUNE CERTIFICATE — G2-P09B-S8-FOUND-EARLY

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Scope:** S8 full/full and both transfer-free one-hole engines.

## Site and predicate

`s8_full_search.cpp:74-113,121-124`; `full_onehole_relax.py:60-96`; `onehole_full_hkkh_relax.py:60-96`. Stop only when a complete route satisfying final filters is found. Otherwise all layouts/orientations/records are exhausted.

## Carrier schema and downstream reads

Incoming complete carrier is `(case, full ports, optional second full ports or one-hole starts, five clean records, class/loop masks)`. Final acceptance reads all endpoints, starts, masks, and pattern position.

## Corrected-schema proof

Initialization and expansion precede the stop. A found witness makes the existential branch SAT regardless of unvisited carriers, so prune preservation holds. The stop condition is the acceptance predicate. A ZERO has no negative early termination; it requires loop exhaustion. Execution order affects time only.

## Evidence

`run_full_shards.py:2-12`, `run_all.py:23-35`, and frozen output files verify all declared ranges/layout counts. Other certificates establish the frontier's completeness.

