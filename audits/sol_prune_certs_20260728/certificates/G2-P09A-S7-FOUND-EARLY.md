# PRUNE CERTIFICATE — G2-P09A-S7-FOUND-EARLY

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Scope:** S7 full/full, full/deficient, and direct deficient/full engines.

## Site and predicate

Frozen archive `incoming/releases/s7_j2_x0_release.zip`, SHA-256
`2a13c2a969474fb80b90ac6eeae0427280b7385eb587378401abeb6f9da4a488`,
contains the four exact production sites:

- `s7_j2_x0_release/s7_full_search.cpp`, SHA-256
  `b214702b9d3f65531d9d6a350aba83e93f4c3f2463d2ded635cc04148a0324e3`,
  `search_case` lines 74-113 and `main` lines 121-124;
- `s7_j2_x0_release/s7_full_def_search.cpp`, SHA-256
  `e4176cc6e04d1c78bd69e258c81c0afe12e55a0ff74a863fd1d3a72394b47285`,
  `searchCase` lines 29-33 and `main` line 34;
- `s7_j2_x0_release/s7_def_full_hkkh_fast.cpp`, SHA-256
  `e33e13277f4513e19585161f84863abd4e7ffb30300aab4e0759f6ac59812737`,
  `search` line 14 and `main` line 15; and
- `s7_j2_x0_release/s7_def_full_hkkh.cpp`, SHA-256
  `1395bff37bdbc4f576033c357c3d8dc34385b32973dff970b5a9b9884133594d`,
  `searchCase` lines 17-27 and `main` line 28.

Each recursion returns early only after a complete visible route passes all
active exact or relaxed invariants; the owning `main` then emits `FOUND` and
returns status 2. Iteration is the literal nested source order (normalized H
orientation, case order, K orientation, chronological region records and
starts); there is no score or extremal tie. Negative results exhaust those
loops and the declared shard range.

## Carrier schema and downstream reads

The full incoming branch carrier is
`(case index,dh,dk,pattern,ordered five region descriptors,H ports,
optional K ports,chronological position,deficient starts,used class/loop
masks,full forbidden class/loop masks,current region record,shard interval)`.
The acceptance predicate reads every port endpoint, all five mask words,
pattern position, case deficiencies, mandatory starts, and the final
full/deficient invariant. The only downstream read of a successful return is
the boolean tested by the owning `main` before it emits `FOUND` and exits 2.

## Corrected-schema proof

Initialization/expansion are unaffected until a witness is found. Prune preservation is existential: once one accepted carrier exists, further carriers cannot change SAT. Acceptance is exactly the condition causing early return. No false ZERO can result from a positive-only stop; zero runs traverse the declared finite frontier.

## Evidence

S7 `run_all.py:13-19` and `verify_release.py:13-24` validate range partition and zero outputs. This certificate does not infer completeness from the early-return code alone; it relies on the separately certified expansions.
