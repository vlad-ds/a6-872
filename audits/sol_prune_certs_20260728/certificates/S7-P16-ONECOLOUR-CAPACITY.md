# PRUNE CERTIFICATE — S7-P16-ONECOLOUR-CAPACITY

**Verdict:** CERTIFIED  
**Category:** BND  
**Cell/branch:** S7 beta-0 one component repeated in three blocks.

## Site and predicate

`s7_j2_geometry.py:59-67` exact enumeration; bound stated in `S7_J2_X0_OBSTRUCTION.md` §2. With four anomaly-adjacent slots and total clean deficiency at most three, maximum capacity is `7+4+3+3=17`, while 18 clean components are required. Reject on strict `17<18`.

## Carrier schema and downstream reads

Incoming anomaly deficiency, clean deficiency budget, four positional endpoint modes, required clean count 18, and exact safe capacity table `S(0..3)=(3,4,7,7)`. Downstream only needs existence of a clean layout.

## Corrected-schema proof

Initialization derives the exact required count. The capacity is the maximum over every deficiency distribution and every clean-chain completion, so it is universal. Strict comparison is theorem-correct. No completion can reach acceptance. Exact geometry independently returns zero for anomaly deficiencies 0–3, providing expansion closure and acceptance cross-check.

**Four obligations:** initialization fixes the required count/budget; expansion
closure is independently checked by exact geometry; prune preservation is the
universal strict capacity bound; acceptance would require the impossible count.

## Evidence

`verify_release.py:10` recomputes `[0,0,0,0]`; safe capacity table is independently checked in the two-/three-hole dependency output.
