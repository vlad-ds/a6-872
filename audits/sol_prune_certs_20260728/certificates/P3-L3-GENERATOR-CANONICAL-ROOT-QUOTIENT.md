# PRUNE CERTIFICATE — P3-L3-GENERATOR-CANONICAL-ROOT-QUOTIENT

**Verdict:** CERTIFIED (inactive on s5–s8 production calls)  
**Category:** O7  
**Scope:** generator root-choice quotient

## Identity

- Source/function: `general_kernel_generator.py::enumerate_kernels`
- Lines: 205–215, 232–235, 256–257
- Predicate: when `canonical_root=True`, retain only histories whose root is
  the least selected loop ID

The carrier is the full `_State`; downstream reads root, loop mask, edge mask,
resources, and exact requirements. Required loops/incidences below a proposed
root reject that root immediately. Additions below the root are rejected, and
the minimum-root invariant is rechecked at acceptance.

## Proof and obligations

This quotients only construction-root histories, not symbol labels or distinct
edge sets. Every nonempty selected loop set has exactly one least ID.

1. **Initialization:** that least loop is among candidate roots.
2. **Expansion closure:** its history may add every other selected loop.
3. **Prune preservation:** every rejected root history maps to the identical
   edge set rooted at its least loop.
4. **Acceptance:** the edge set and all non-root record fields are unchanged.

Order among candidate roots is irrelevant. The s5–s8 residual engine passes
`canonical_root=False` with a fixed mandatory root, so no production cell
depends on this quotient. It is recorded because it is live generator code,
not as an O6 label-symmetry claim.

The bounded conformance receipt exercised both canonical-root and fixed-root
configurations with zero edge-mask differences.

