# PRUNE CERTIFICATE — P1-J3-DIRECT-JOINS

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Owner/scope:** `cellclass:d4-l1s1j3-metric`, all four multiplicity forms

## Identity and predicates

Sources:

- `src/s1_j3_t4_search.cpp`, lines 21–25;
- `src/generic_two_lazy.cpp`, lines 17–29;
- `src/three_color_dp.cpp`, lines 20–50.

At every chronological slot the engines reject exactly:

- an empty direct seam with `W[source][target]!=3`;
- a nonempty record whose oriented start/exit does not give the required
  predecessor, successor, or between W3 seam; or
- any record/kernel whose class or loop mask intersects accumulated support.

Retained masks are bitwise-unioned. Iteration is kernel file order, case/
layout order, catalogue vector order, then physical successor order `0..5`.
No best/tie selection occurs.

## Full state and downstream reads

State contains exact component deficiencies and word, ordered region
descriptors (including empty), occurrence index for each colour, every
oriented kernel path `(start,exit)`, current known source/target ports,
`Mask{c0,c1,l0,l1,l2}`, remaining resource totals, and immutable
`W,suc3,pre3,REL,ALPHA,pl,pc`. A clean
`Rec{start,exit,c0,c1,l0,l1,l2}` supplies all dynamic join data. All these
fields are read by subsequent joins or acceptance.

## Direct proof and obligations

An exact-weight-three chronological path must have every adjacent seam at W3.
A simple cover cannot reuse a rotation class or marked loop. Thus every
rejected extension violates a necessary condition of every completion.

1. **Initialization:** complete kernel/case/layout carriers enter the first
   join.
2. **Expansion closure:** every seam-compatible, support-disjoint oriented
   next record/kernel is enumerated.
3. **Prune preservation:** a rejected child has empty continuation; retained
   children keep exact union state.
4. **Acceptance:** the full union reaches the exact terminal predicate.

O7 normalization preserves W and incidence masks; exact caches preserve the
record vectors; resource feasibility occurs before these stronger direct
checks. None can make a failed seam/disjointness test later become true.

## Evidence and conclusion

The symbol-equivariance receipt checks W3 and support transport exhaustively.
The predicate itself is definitional, so no producer-generated finite
universe is needed. DIRECT is certified.
