# PRUNE CERTIFICATE — G2-P01C-ENDPOINT-MODE

**Verdict:** CERTIFIED  
**Category:** INV  
**Scope:** S7/S8 anomaly-adjacent clean chains.

## Site and predicate

`five_hole_j1_obstruction.py`, `endfull/mode_ok/templ_mode`, lines 105–118. Reject a chain when an anomaly-adjacent initial endpoint has at least four consecutive full (`q=0`) macros for modes `i,b`, or the terminal endpoint has at least four for modes `t,b`. Comparison is `>=4`; traversal order does not affect it.

## Carrier schema and downstream reads

Incoming full ordered chain tuple, each macro's `q`, and endpoint mode `u/i/t/b`. Downstream reads chain start/exit, class/loop masks, and the mode-derived endpoint admissibility.

## Corrected-schema proof

Initialization computes the run from the complete candidate chain. Expansion is already complete at this program point; no later replacement changes `q` order. Prune preservation is the endpoint-safe four-full wall invariant for every physical realization of the same macro chain. Acceptance requires anomaly-adjacent endpoint safety, so a rejected chain cannot be accepted. The check follows exact chain generation and precedes relabeling; relabeling preserves `q` and endpoint order.

## Evidence

`two_three_hole_maxsplit_obstruction.py:92-125` independently recomputes `safe_initial=safe_terminal=safe_both=[3,4,7,7]` and both directional four-full overlap profiles over all 720 states.

