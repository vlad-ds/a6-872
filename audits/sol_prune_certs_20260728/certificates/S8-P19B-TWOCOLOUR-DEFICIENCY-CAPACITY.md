# PRUNE CERTIFICATE — S8-P19B-TWOCOLOUR-DEFICIENCY-CAPACITY

**Verdict:** CERTIFIED  
**Category:** BND  
**Cell/branch:** S8 beta-0 two-colour allocations `(0,2),(1,1),(2,0)`.

## Site and predicate

`s8_j2_geometry.py:36-45`; proof §3. With all deficiency spent on anomalies, five safe clean slots have capacity at most `5*3=15`, below 16 required clean components. Reject on strict `15<16`.

## Carrier schema and downstream reads

Deficiency pair `(dH,dK)`, clean deficiency zero, five positional safe modes, required count 16, and exact safe table. Downstream reads only whether a layout exists.

## Corrected-schema proof

Initialization derives zero clean deficiency for the three allocations. The per-slot safe bound is universal; summing all five is the exact maximum over completions. Strict comparison matches the theorem. Exact geometry independently returns no layouts, so no accepted carrier is removed. Pattern iteration covers all three normalized words before the empty result.

**Four obligations:** initialization fixes the zero clean budget; expansion
closure is checked by exact geometry over all words; prune preservation is the
universal `15<16` bound; acceptance would require 16 clean components.

## Evidence

S8 expected geometry table and `verify_release.py` recomputation both record zero for `0,2`, `1,1`, and `2,0`.
