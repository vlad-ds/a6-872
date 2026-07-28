# PRUNE CERTIFICATE — P3-L3-S10-ONE-HOLE-FEASIBILITY

**Verdict:** CERTIFIED  
**Category:** INV / BND / DIRECT  
**Scope:** `cellclass:d4-l3-support`, s10 d1 exact-kernel branch

## Identity

- Source:
  `pro/r0r1/superperm_certificate_pipeline/s10_exact_kernel_search.py`
- Tree attachment/cap: lines 18–30
- Allowed full loops and deficient-loop/omission gates: lines 38–51

## Predicate and carrier

Candidate carries `(layout,r0,r1,r2,a2,cost)`; chain records retain complete
clean class/loop masks and ports. Outer search tries all 144 deficient loops
and each of five omissions. It rejects a clean loop, a remaining deficient
support touching a clean class, or omission of either required start
incidence. Nonroot loops are full and must avoid clean masks. Tree expansion
adds a full loop iff its support meets accumulated classes exactly once, and
stops at 11 loops.

## Proof and obligations

The exact sector has one deficiency-one loop and all others full. Rooting the
beta-zero incidence tree at that unique loop, every nonroot loop has exactly
one parent class and admits a parent-before-child order. Conversely each
one-intersection addition preserves a tree. Since
`sigma_H=|L_H|-1` and `s=10`, `|L_H|<=11`; equality is retained.

1. **Initialization:** every possible `(D,omission)` is tried.
2. **Expansion closure:** every allowed parent-before-child full-loop
   attachment is tried.
3. **Prune preservation:** each rejected support violates clean disjointness,
   a mandatory start, tree beta zero, or the surplus bound.
4. **Acceptance:** exact edges are rebuilt and passed to complete metric/port
   checks.

The deterministic run reports 1,279,816 complete one-hole trees. That census
and `ROOTED_TREE_COMPLETENESS.md` are provenance/specification, not the bounded
general-generator conformance receipt.

