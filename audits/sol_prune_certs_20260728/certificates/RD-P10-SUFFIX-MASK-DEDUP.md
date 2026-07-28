# PRUNE CERTIFICATE — RD-P10-SUFFIX-MASK-DEDUP

**Verdict:** CERTIFIED  
**Category:** SUB  
**Owner:** `cellclass:d4-s2j2-twocolour`

## Exact site

`pro/theorems/s2_j2_x1_release/s2_j2_port_search.cpp:50-71`,
`suffixQ`. After the entire suffix geometry has been resolved, `out` is
sorted and uniqued on exactly

```text
(class_mask.a, class_mask.b,
 loop_mask.a, loop_mask.b, loop_mask.c).
```

The first lexicographic equal-mask record is final-kept. The dedup occurs
before insertion in `Csuf`, after all suffix endpoint joins.

## Full state and downstream reads

Before dedup an `Agg` also contains `s,e`, and construction history includes
the K port, region records, and order. The only consumer is
`searchCase:80-81`, which increments a counter and tests
`disj(pref,z)`. It reads exactly the five masks and no endpoint or history.

## Corrected SUB proof

Equal keys have equal continuation language at this same program point,
because the suffix is complete and downstream has only the final prefix
disjointness test. The retained equal-mask element is final-kept; later cache
insertion stores the whole deduplicated vector and does not evict it.

1. **Initialization:** every suffix is constructed through exact region
   queries.
2. **Expansion closure:** suffix expansion is complete before comparison.
3. **Prune preservation:** every dropped record has the final-kept equal-mask
   dominator.
4. **Acceptance:** the only later predicate reads the five-field key.

This is a genuine projected-key SUB, but the projection is proved against the
full remaining read set.
