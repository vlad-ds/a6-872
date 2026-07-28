# PRUNE CERTIFICATE — P3-L3-METRIC-TRANSITION-TARGET-DEDUP

**Verdict:** CERTIFIED  
**Category:** SUB  
**Scope:** all l3 exact-kernel consumers

## Identity and predicate

- Source/function: `solb/solb4_metric_path_covers.py::_component_data`
- Lines: 152–160
- Predicate: after independently deriving the proper and improper next
  generators, append a target edge only when it is not already in `targets`

The carrier schema is the exact source edge and complete target edge. Equality
is full edge-pair equality; no target attributes or transition multiplicity
are downstream semantics. The adjacency DFS reads only whether each target
edge is available.

## Four program-point obligations

1. **Initialization:** both metric transition formulas are evaluated.
2. **Expansion closure:** every distinct present target is retained.
3. **Prune preservation:** a duplicate formula result has the identical
   successor and continuation language.
4. **Acceptance:** path records depend on chosen edge transitions, not which
   formula produced an equal target.

Formula order only selects the identical first occurrence. This composes with
the complete cover DFS. No independent finite receipt is claimed; exact edge
equality is the certificate.

