# PRUNE CERTIFICATE — P3-L3-ENGINE-ALLOWED-LOOP-BOUND

**Verdict:** CERTIFIED  
**Category:** BND / DIRECT  
**Scope:** `cellclass:d4-l3-s5-j1` through `s8-j1`

## Identity

- Source/function: `solb/solb5_l3_residual_engine.py::_allowed_loop_mask`
- Lines: 739–746
- Predicate: remove clean-side loops and any loop whose full support meets the
  clean class mask in more than `candidate.d_a` classes

The full candidate schema is at lines 150–165. This site reads `d_a`,
`class_mask`, and `loop_mask`; later generation reads those plus required
incidences/loops and full-loop obligations.

## Bound proof and strictness

Every selected anomalous incidence must avoid every clean selected class.
For a proposed loop, each full-support class already in `class_mask` forces
one omitted incidence. Thus that loop alone has deficiency at least the
intersection count. Total anomalous deficiency is exactly `d_a`, all loop
deficiencies are nonnegative, and there is no refund. The code rejects only
`count>d_a`; equality is retained.

## Four obligations

1. **Initialization:** all 144 loops except literal clean-loop conflicts begin
   allowed.
2. **Expansion closure:** every loop not disproved by the lower bound remains
   available to the exact generator.
3. **Prune preservation:** a removed loop cannot occur in any exact-deficiency
   completion.
4. **Acceptance:** the generator rechecks exact deficiency and clean-mask
   disjointness.

Loop enumeration order is irrelevant. The bounded generator conformance
receipt does not test this engine-level mask; this certificate rests on the
universal forced-omission bound.

