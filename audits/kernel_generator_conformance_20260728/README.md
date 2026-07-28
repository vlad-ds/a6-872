# Kernel-generator conformance receipt (2026-07-28)

This audit independently rebuilds the six-symbol incidence design from
`itertools.permutations`; its oracle imports no production or campaign module.
`production_adapter.py` is the only module that imports the frozen, byte-identical
production snapshot. It compares exact selected-edge-mask sets stratum by stratum.

Coverage:

- the review seed's original 10-loop, 3-loop universe;
- a widened 12-loop, 3-loop universe in a fixed-root, required-incidence,
  forbidden-class/loop configuration matching the production API contract;
- an 8-loop, 4-loop spot census with per-loop deficiency at most one;
- a deliberately broken `r >= 2` continuation rule, which misses 3,456 valid
  widened-universe kernels and therefore confirms that the oracle detects the
  feared under-generation direction.

The receipt covers 10,219,660 raw incidence-mask assignments and queries 423
exact `(beta, delta)` strata, including every zero-count stratum in the safe
finite grids `0 <= beta <= 4k` and `0 <= delta <= k*max_deficiency`.
Production and independent sets have symmetric difference zero in every
stratum. `receipt.json` contains counts and SHA-256
digests for both sides, source and line-span hashes, design hashes, and
negative-control results.

Run from the containing package or campaign root:

```sh
python3 audits/kernel_generator_conformance_20260728/check_receipt.py
```

The checker recomputes the complete receipt, compares it byte-for-byte with
`receipt.json`, then compares its deterministic stdout byte-for-byte with
`expected_output.json`.
