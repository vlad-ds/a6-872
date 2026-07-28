# PRUNE CERTIFICATE — P1-J3-JOIN-CACHES

**Verdict:** CERTIFIED  
**Category:** SUB  
**Owner/scope:** `cellclass:d4-l1s1j3-metric`, all T4, two-shape, and
three-colour consumers

## Identity and cache keys

Sources:

- `src/s1_j3_t4_search.cpp`, lines 19–23;
- `src/generic_two_lazy.cpp`, lines 8–9;
- `src/three_color_dp.cpp`, lines 8–9.

`after` and `before` cache by `(category,source-or-target)`;
`between` caches by `(category,source,target)`. On a hit the final stored
vector is returned. On a miss, records are appended in fixed successor/
predecessor and catalogue-vector order and the whole vector is installed.
Hash collisions are resolved by full key equality; no value tie is selected.

## Full state and downstream reads

Dynamic input is category ID, known physical port(s), immutable catalogue
`Cat{B,L,mode,vector<Rec>}`, `Rec{start,exit,c0,c1,l0,l1,l2}`, and immutable
`W,suc3,pre3,REL,ALPHA,pl,pc`. Cached values retain every Rec field and retain
duplicates. Downstream reads all endpoints/masks for later W3 seams,
disjointness, mask union, and terminal coverage.

## SUB claim and obligations

For a fixed complete key, catalogue and immutable tables are unchanged for
the process, so recomputation produces the same ordered Rec vector. A cache
hit and miss have equal continuation languages.

1. **Initialization:** the first request computes the full vector.
2. **Expansion closure:** every later request with that complete key sees all
   successors.
3. **Prune preservation:** memoization replaces recomputation by an equal
   final-kept same-site value.
4. **Acceptance:** every later-read field is present in the cached records.

O7 transport occurs before insertion of oriented records and is already
represented in the port key/value. No global mode or deficiency influences a
join once category and physical ports are fixed.

## Conclusion

Key completeness is proved syntactically against every downstream read.
This is exact memoization, not abstraction by a partial hash; SUB is
certified.
