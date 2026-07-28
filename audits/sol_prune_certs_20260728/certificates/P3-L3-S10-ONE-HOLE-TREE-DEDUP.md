# PRUNE CERTIFICATE — P3-L3-S10-ONE-HOLE-TREE-DEDUP

**Verdict:** CERTIFIED  
**Category:** SUB  
**Scope:** `cellclass:d4-l3-support`, s10 d1 exact-kernel branch

## Identity and schema

- Source/function:
  `pro/r0r1/superperm_certificate_pipeline/s10_exact_kernel_search.py::
  tree_states`
- Lines: 18–30

At one depth the live record is `(loop_mask,class_mask)` with immutable
candidate-local deficient loop `D`, omitted class, required-loop mask, allowed
full-loop universe, and cap. Since `D` and its omission fix the deficient
incidences and every other loop is full, `(loop_mask,D,omission)` uniquely
determines the exact edge set; `class_mask` is redundant but retained.

`levels` and `nextlev` are sets, so insertion-order histories reaching an
equal complete record are deduplicated without a score tie.
The exact predicate is full `(loop_mask,class_mask)` equality at one depth.

## Four obligations

1. **Initialization:** the exact deficient-root record is present.
2. **Expansion closure:** equal states have identical full-loop attachment
   choices.
3. **Prune preservation:** the retained equal state has the same future tree
   and cover language.
4. **Acceptance:** yielded states reconstruct identical exact `E` and therefore
   identical metric covers and ports.

Loop/set order changes discovery only. `ROOTED_TREE_COMPLETENESS.md` gives the
same exact-once proof. The recorded 1,279,816 components are finite execution
evidence/provenance, not independent conformance.
