# PRUNE CERTIFICATE — P3-L3-ENGINE-COVER-CACHE

**Verdict:** CERTIFIED  
**Category:** SUB  
**Scope:** `cellclass:d4-l3-s5-j1` through `s8-j1`

## Identity

- Source/function: `solb/solb5_l3_residual_engine.py::run_r2`
- Lines: 847 and 884–903
- Key: exact kernel `edge_mask`
- Value: `CoverSummary(total,endpoints_by_start_pair)`

The exact predicate is key equality; the same-site carrier schema is that
key plus the complete summary.

`summarize_metric_covers`, lines 806–827, reconstructs selected edges solely
from `edge_mask`, enumerates every two-path cover, and stores every sorted
start pair, exit pair, and multiplicity. Candidate starts, middle/terminal
ports, omega, and identity are read only after the cache lookup.

## Four obligations

1. **Initialization:** a miss computes the complete metric-cover set.
2. **Expansion closure:** equal edge masks reconstruct identical edge sets and
   cover languages.
3. **Prune preservation:** a hit substitutes a same-site equal summary,
   including multiplicities.
4. **Acceptance:** fixed starts and exact port weights are applied to the
   reused complete summary.

First-candidate order changes only cache accounting. The final semantic
counts are additive and order invariant. No independent cover-cache receipt
exists; exact key dependency and the certified metric enumerator establish
the result.
