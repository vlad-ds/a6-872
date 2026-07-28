# PRUNE CERTIFICATE — P3-L3-ENGINE-LOOP-CAP

**Verdict:** CERTIFIED  
**Category:** BND  
**Scope:** `cellclass:d4-l3-s5-j1` through `s8-j1`

## Identity and predicate

- Source: `solb/solb5_l3_residual_engine.py`
- Sites: `enumerate_candidate_kernels`, lines 749–773; `run_r2`, line 843
- Predicate: enumerate loop counts `1..s+1`, inclusively, and no larger count

The carrier is a `ResidualCandidate` plus `max_loops`; accepted kernel records
carry `(loop_count,edge_mask)`. Downstream cover generation and checkpoints
read both values.

For a connected incidence kernel,
`sigma_H=|L_H|-1+beta_H`. These cells request `beta_H=0`, and global local
surplus is `s`, so every possible component has `|L_H|<=s+1`. Equality is
enumerated. There is no tie or order dependence.

## Four obligations

1. **Initialization:** loop count one is included.
2. **Expansion closure:** every integer count through the universal upper
   bound receives a complete exact-generator call.
3. **Prune preservation:** counts above the cap violate the surplus budget and
   have empty completion language.
4. **Acceptance:** all emitted kernels retain their exact loop count for
   downstream census and cover checks.

The manifest validates the expected cap before execution. The conformance
receipt is not a cap proof; this algebraic bound is.

