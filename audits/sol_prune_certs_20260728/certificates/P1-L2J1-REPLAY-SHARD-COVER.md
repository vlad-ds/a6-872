# PRUNE CERTIFICATE — P1-L2J1-REPLAY-SHARD-COVER

**Verdict:** CERTIFIED for the clean-room replacement receipts; original
release provenance remains unavailable  
**Category:** DIRECT  
**Owner/scope:** `cellclass:d4-l2j1-column`, replayed cut/layout/kernel domains

The release ships no historical shard logs or aggregate, so those artifacts
receive no coverage credit. The replacement
`replay_1/evidence/l2_j1/independent_engine.py` partitions explicit half-open
integer domains, writes each interval and item count, sorts worker results by
identity, and asserts exact domain order before aggregation. The bound
`comparison.json`, SHA-256
`44ec7ea2139f9ff1a7ebb3922e2f43b651852084a94f1e8c186f14ea1f71084a`,
reports `all_pass=true` over 120 comparisons and exact disjoint full-cover
receipts for every replayed domain.

Carrier is `(family,global identity,half-open shard interval,full per-identity
result)`. Downstream reads the union and scalar/hash aggregates. Every domain
identity lies in exactly one interval; worker order is erased only after
identity sorting; aggregation includes every result once. This replacement
certifies coverage for the direct singleton and intended `[4,139)` two-loop
families. It does not rehabilitate the distributed `s1_full_hash.py` default,
which remains FAILED and fail-stopped.
