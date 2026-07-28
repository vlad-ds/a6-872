# PRUNE CERTIFICATE — P3-L3-METRIC-COVER-DEDUP-QUOTIENT

**Verdict:** CERTIFIED  
**Category:** SUB / O7  
**Scope:** all l3 exact-kernel consumers

## Identity

- Source/function: `solb/solb4_metric_path_covers.py::k_path_covers`
- Lines: 222–229 and 290–317
- Predicate: sort path records by generator start, then insert the complete
  cover tuple into `answers: set[PathCover]`

The record includes generator start, physical exit, and every ordered edge in
the path. Sorting quotients only the order of the `k` unlabeled paths.
Set equality then discards only a fully equal canonical cover. There is no
lossy projection and no score tie.
The same-site carrier schema is that complete canonical cover tuple.

## Four obligations

1. **Initialization:** every legal DFS link assignment is reached.
2. **Expansion closure:** canonicalization occurs only after a complete cover
   is constructed and validated.
3. **Prune preservation:** an equal canonical cover has exactly the same
   downstream starts, exits, edge paths, and multiplicity as a set element.
4. **Acceptance:** consumers use starts/exits and, for verification, the full
   paths retained in the record.

DFS discovery and equal-outdegree order cannot change the returned sorted set.
The O7 quotient is path-label exchange only. No independent finite receipt is
needed beyond the explicit full-record equality.
