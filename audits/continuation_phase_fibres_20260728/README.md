# Risk D: phase-divergent packed-fibre containment (2026-07-28)

## Verdict

All three finite representative-family checks pass. No consumer in the exact
tested domains reads a field that its input serialization lost, and no
phase-divergent packed fibre has a consumer-visible split.

This is scoped containment, not global continuation congruence or global
forward simulation. The open `gap:continuation-abstraction` remains tier `L`.

The fail-fast family order was:

1. component-kernel;
2. residual-forest;
3. case/layout.

Each family passed before the next checker was run.

## Seed

Every checker regenerates the danger set through the shared, hash-pinned
`audit_common.py` machinery from the exact frozen source in
`vendor/s1_j2_x0_complete_release.zip`:

- 2,110 packed fibres with differing trailing phase histories;
- 5,279 raw macro-chain members;
- 112 categories;
- fibre sizes `{2: 1603, 3: 27, 4: 468, 10: 12}`;
- modes `{b: 700, i: 700, t: 700, u: 10}`;
- budgets `{2: 4, 3: 27, 4: 70, 5: 178, 6: 322, 7: 660,
  8: 333, 9: 516}`;
- distinct-q-sequence counts
  `{2: 1603, 3: 27, 4: 468, 8: 12}`.

The canonical regenerated-seed digest is
`dccfd9dc3e9bc0b0e06176f7cfd0a38f02ea91fb62c2a7da862e0077974d027c`.
The archive SHA-256 is
`d60e93782109240d2042b131ae368d285ee4f36ab666e9e616cc2a5db76cf564`.

The archived diagnostic `packed_collision_witness.json` from the earlier audit
is not used as the seed: its two rows have the same trailing phase. These
checkers regenerate all 2,110 actually phase-divergent fibres.

## Family receipts

### Component-kernel

`check_component_kernel.py` source-binds:

- `compact_two_all.cpp`, especially lines 7-10, 18-20, 23-26, and
  30-58;
- `build_component_kernels.cpp`, especially lines 2, 6, and 8;
- all ten shipped `S2_d*.bin` and `T2_d*.bin` two-path kernel files.

The consumer schema contains only ordered path endpoints and class/loop
masks. The selected incidence edges and path-cover construction history are
not serialized. The checker compares every raw member's packed-field
observation in:

- 1,084 kernel records;
- 2,287,240 fibre/kernel contexts;
- 5,722,436 raw-member/kernel contexts.

There are zero within-fibre splits. See
`component_kernel_receipt.json`.

### Residual-forest

`check_residual_forest.py` source-binds:

- `build_s3_catalogues.py:198-213,245-272`;
- `reverse_10_hkkh_emit.cpp:30-35,67-74,158-196,260-311,351-383,479-486`;
- `exact_forest_generic.cpp:3-5,15-19,21-113,115-121`;
- the retained producer-identity commands.

This interface does not discard the relevant raw distinction. The catalogue
builder derives sorted omitted-incidence identifiers from the raw chain,
serializes them in a 59-byte clean record, the emitter retains them in its
65-byte state, and the forest consumer reconstructs each clean root from
those identifiers.

Exact intersection:

- 72 of the 2,110 fibres are in the current S3-recut record domain;
- they contain 144 raw members across 33 seed categories;
- the other 2,038 fibres are classified out of domain;
- each fibre's two members are distinguished after enrichment;
- 144 expected category-keyed signatures occur, with zero missing rows,
  mismatches, or within-fibre enriched collisions.

There are only 48 globally unique 59-byte rows because the same row bytes may
legitimately occur under different category keys. The claim is therefore
category-keyed uniqueness and within-fibre separation, not 144 globally
distinct byte strings.

The full upstream enriched table is 82,710,228 bytes (SHA-256
`6ace7adf70cfe8afd6620108252174e6bca6eda56cd90ae8cf615c9f87260bb7`)
and is deliberately not vendored. `vendor/residual_projection.json` is a
deterministic 144-row projection recording the exact upstream category and
row positions. It is honest source-bound membership evidence for the
72-fibre intersection, not an independent global-table check. A maintainer
with the two full upstream inputs can rebuild it with:

```sh
/usr/bin/python3 -B build_residual_projection.py \
  --records /path/to/s3_all_fd_enriched_records.bin \
  --cases /path/to/s3_all_fd_cases.txt
```

See `residual_forest_receipt.json`.

### Case/layout

`check_case_layout.py` source-binds `build_cases.py:16,43,51-54` and
`compact_two_all.cpp:7-10,19,23-26,30-58`. It checks that absent clean
regions remain explicit `-1` values in a fixed five-position chronology and
that the three production words select the retained before/between/after
roles. Every role observation includes both packed endpoints and all masks.

Exact census:

- 749,745 cases and all 209 categories;
- patterns HHKK, HKHK, and HKKH;
- all 2,110 fibres and all 5,279 raw members represented;
- 866,997 case-slot/fibre contexts, with zero splits;
- zero missing packed rows and zero multiplicity mismatches;
- 101,358 cases containing an explicit empty slot;
- empty-slot position occurrences
  `20,670 / 20,724 / 20,730 / 20,724 / 20,670`.

See `case_layout_receipt.json`.

## Historical S4 positional loss

The frozen S4 defect is real and remains open:

- `historical_build_s4_one_data.py:19-25` writes only present category IDs and
  loses the chronological position of an empty slot;
- `historical_one_colour_full_s5.cpp:6,8,10` unconditionally reads four IDs and
  selects position-dependent seam predicates;
- the retired table has four short rows, while the corrected table inserts
  `-1` once in each of positions 0 through 3.

The S4 table has 39 categories and its exact category-key intersection with
the 2,110-fibre S1 seed is empty: 0/2,110 fibres. It is therefore an explicit
historical/unexamined scope, not a current in-seed STOP.

## Run offline

From the package or campaign root:

```sh
/usr/bin/python3 -B audits/continuation_phase_fibres_20260728/check_component_kernel.py
/usr/bin/python3 -B audits/continuation_phase_fibres_20260728/check_residual_forest.py
/usr/bin/python3 -B audits/continuation_phase_fibres_20260728/check_case_layout.py
shasum -a 256 -c audits/continuation_phase_fibres_20260728/SHA256SUMS
```

The system Python is 3.9. The exact frozen source bytes are unchanged and
hash-pinned. Its `int.bit_count()` calls occur in proof branches that these
catalogue-regeneration checks do not invoke; shared checker code uses the
Python-3.9-compatible `bin(value).count("1")`.

Each checker recomputes its complete receipt, compares it byte-for-byte with
the committed JSON, fails closed on source/data hash or census drift, and
prints the receipt only after a match.

## Still open

The three checks do not prove:

1. one global alpha, successor, terminal, and continuation contract for all
   21 frozen releases;
2. raw-to-packed fibres and exact congruence for every frozen catalogue;
3. the invalid frozen S4 one-colour/full parsing and enumeration;
4. provenance and case attribution for the 3,280 retained S3 old-only rows;
5. semantic equivalence of all heterogeneous producer versions;
6. other chronological words, arities, multiplicities, or deficiency sectors;
7. nonempty HHKK/HKHK state-universe equality;
8. a raw-case bijection for equal empty-state sets;
9. reversal equivariance for annotations outside overlap/incidence flags;
10. Q-orbit, C5, and other untested symmetries;
11. retained S3 B1 and parts of B2, B4, and B6 case/layout/shard completeness;
12. producer completeness outside the replacement directories;
13. global safe polarity for every numeric abstraction;
14. a global proof that every terminal and successor reads only its serialized
    signature.
