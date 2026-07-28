# PRUNE CERTIFICATE — S7-P14-DEFICIENT-FULL-R1

**Verdict:** CERTIFIED  
**Category:** INV  
**Cell/branch:** S7 direct reversal-fixed HKKH one-hole/full and three-hole/full.

## Site and predicate

Frozen archive `incoming/releases/s7_j2_x0_release.zip`, SHA-256
`2a13c2a969474fb80b90ac6eeae0427280b7385eb587378401abeb6f9da4a488`,
contains both exact direct HKKH implementations:

- deficiency one:
  `s7_j2_x0_release/s7_def_full_hkkh_fast.cpp`, SHA-256
  `e33e13277f4513e19585161f84863abd4e7ffb30300aab4e0759f6ac59812737`,
  `fullM` line 11, `defok` line 12, `search` line 14, and `main` line 15;
- deficiency three:
  `s7_j2_x0_release/s7_def_full_hkkh.cpp`, SHA-256
  `1395bff37bdbc4f576033c357c3d8dc34385b32973dff970b5a9b9884133594d`,
  `fullMask` line 13, `defOK` line 14, `searchCase` lines 17-27, and
  `main` line 28.

Both reject an owned boundary loop, an owned mandatory start class, or
`omega>d`; equality is kept. The checks occur before accepting an
orientation and after each chronological clean-mask union. Loops, cases,
records, starts and full orientations are visited in their stored or
ascending integer order; no tie representative is selected.

## Carrier schema and downstream reads

Incoming normalized first deficient start `A`, second start `hs`, exact full `Ports`, clean masks, `GD`, and ordered HKKH case records. Downstream reads both deficient starts, all full-port endpoints/masks, every clean endpoint/mask, and the exact pattern.

## Corrected-schema proof

Initialization tests the mandatory starts against full support. Expansion unions records in chronological order and rechecks the monotone invariant. A failure cannot be repaired by later ownership additions. Arbitrary deficient exits are a superset, so no realizable carrier is omitted. Final acceptance requires `defok`. Reversal does not consume HKKH; direct enumeration covers it.

**Four obligations:** initialization checks the first mandatory carrier;
expansion closure unions every chronological record; prune preservation is the
monotone R1 failure; acceptance requires the final `defok`.

## Evidence

`verify_release.py:21-24` validates 85 one-hole HKKH layouts and one three-hole HKKH layout, all declared orientations, and zero finals. O7 coverage of the other two words is separate.
