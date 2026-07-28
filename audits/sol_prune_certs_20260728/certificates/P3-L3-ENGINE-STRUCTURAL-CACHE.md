# PRUNE CERTIFICATE — P3-L3-ENGINE-STRUCTURAL-CACHE

**Verdict:** CERTIFIED  
**Category:** SUB  
**Scope:** `cellclass:d4-l3-s5-j1` through `s8-j1`

## Identity and schema

- Source: `solb/solb5_l3_residual_engine.py`
- Key definition: `ResidualCandidate.structural_key`, lines 173–182
- Cache site: `run_r2`, lines 843–869

Key:

```text
(d_a,class_mask,loop_mask,required_incidences,
 required_loops,full_loops,max_loops)
```

Cached value: complete tuple of `(loop_count,edge_mask)`.

The exact predicate is equality of every displayed key coordinate.

The omitted candidate fields are task/identity hashes, omega, and four
physical starts. None is read by `_allowed_loop_mask` or
`enumerate_candidate_kernels`. Fixed root is derived from the ordered first
required incidence, which is in the key. Physical starts and exits are read
only after cache lookup.

## Carrier and obligations

Cache equality is the same-site carrier relation. First producer wins, but the
producer is a pure function of the key and immutable design.

1. **Initialization:** a miss runs the full generator.
2. **Expansion closure:** equal keys issue identical generator specifications.
3. **Prune preservation:** a hit reuses an equal complete kernel language.
4. **Acceptance:** candidate-specific port association is applied after reuse.

Candidate iteration order affects hit/miss attribution only, not kernels or
verdict. The conformance receipt source-audits this exact seven-coordinate key
at lines 173–182; that is implementation evidence, while the dependency audit
above proves completeness.
