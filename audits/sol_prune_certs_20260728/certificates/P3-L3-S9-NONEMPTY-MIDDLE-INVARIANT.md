# PRUNE CERTIFICATE — P3-L3-S9-NONEMPTY-MIDDLE-INVARIANT

**Verdict:** CERTIFIED  
**Category:** INV  
**Scope:** l3 s9 beta-zero, two-block, x=0 branch

- Source/function: `solb4_l3_s9_engine.py::enumerate_r1`
- Lines: 409–414
- Predicate: reject `r1` when start or exit is `None`

The carrier schema is the full chain record, which retains the explicit empty marker through absent
start/exit. At `x=0`, two consecutive pieces of the anomalous component with
no intervening clean block are one chronological block, contradicting the
selected beta-zero two-block branch.

## Four program-point obligations

1. **Initialization:** empty and nonempty middle records enter from the
   complete primitive.
2. **Expansion closure:** all nonempty records reach second-start expansion.
3. **Prune preservation:** an empty middle record belongs to a different
   chronological block type and has empty language in this branch.
4. **Acceptance:** retained start/exit are copied for exact port acceptance
   and are downstream reads.

There is no tie or order dependence. The explicit
`empty_middle_rejected` census is finite implementation evidence.
