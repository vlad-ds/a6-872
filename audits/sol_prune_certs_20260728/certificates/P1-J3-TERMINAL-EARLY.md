# PRUNE CERTIFICATE — P1-J3-TERMINAL-EARLY

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Owner/scope:** `cellclass:d4-l1s1j3-metric`, all shipped search branches

## Identity and exact behavior

Terminal/early-return sources:

- `src/s1_j3_t4_search.cpp`, lines 24–25;
- `src/generic_two_lazy.cpp`, lines 21–30;
- `src/three_color_dp.cpp`, lines 24, 27–30, 34–50, and 51–53;
- `src/run_two_shapes.py`, lines 15–25;
- `src/run_three_color_chunk.py`, lines 7–16;
- root `verify_release.py`, lines 70–133.

`exact(mask)` requires all 120 class bits and exactly 25 loop bits. A solver
returns FOUND immediately on its first exact union. Runners stop collection
on a nonzero/non-zero-verdict child. Conversely a ZERO is accepted only when
the verifier sees the exact complete job/index set and every child has a
zero return and matching ZERO output.

## Full state and downstream reads

Terminal state contains the complete accumulated
`Mask{c0,c1,l0,l1,l2}`, exact cell component count 25, all completed
chronological seams, job identity, result code/stdout, and for aggregation
the exact shape/deficiency/pattern or index. The verifier reads every
identity field, row count, return status, and terminal counters needed to
reject a short run.

## Proof and four obligations

A single exact union is a witness that refutes the claimed zero, so returning
early on FOUND cannot create a false zero. On the zero path, fail-closed
verification requires exhaustive job coverage.

1. **Initialization:** each declared job enters one solver process.
2. **Expansion closure:** recursive false returns occur only after all local
   alternatives; outer zero requires all jobs.
3. **Prune preservation:** FOUND early termination preserves the decisive
   accepting carrier; no early-success shortcut exists for ZERO.
4. **Acceptance:** exact class coverage and 25 pairwise-disjoint loop supports
   are the cell's complete terminal condition.

Thread execution order is irrelevant because result identity/index is checked
as a set. A crash, nonzero unexpected code, missing row, duplicate index, or
short interval cannot pass the frozen verifier.

## Evidence and conclusion

The verifier requires 10 T4 layouts, 130 two-shape jobs, and all 1,485
three-colour indices. The independent checker separately confirms the latter
job universe. DIRECT early termination is certified.
