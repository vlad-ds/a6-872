# INDEX / SCOPE TRANSFER — RD-P16-GENERAL-KERNEL-SHARED

Verdict: INDEX; the nine linked per-prune certificates carry the verdicts

Category: scope transfer for INV / BND / SUB / O7

Owners: `cellclass:d4-s2j2-twocolour`,
`cellclass:d4-s3j2-twocolour`, and `cellclass:d4-s4j2-twocolour`

RD-P16 is not a bundled per-prune certificate.

## Exact frozen identity

The exact production files are:

- `pro/theorems/s2_j2_x1_release/general_kernel_generator.py`;
- `pro/theorems/s3_j2_x1_release/general_kernel_generator.py`;
- `pro/theorems/s4_j2_maxsplit_release/general_kernel_generator.py`.

Each has SHA-256
`95af13d90374c627e5b78ae1beca44ee010847baeb21f03656bc85d6fc39164b`.
The independent kernel-generator conformance receipt checks this frozen
implementation identity.

## Per-prune certificates transferred

- `certificates/P3-L3-GENERATOR-ROOT-CONSTRAINTS.md`
- `certificates/P3-L3-GENERATOR-SUBSET-DEFICIENCY.md`
- `certificates/P3-L3-GENERATOR-RESOURCE-FEASIBILITY.md`
- `certificates/P3-L3-GENERATOR-CONNECTED-ATTACHMENT.md`
- `certificates/P3-L3-GENERATOR-CANONICAL-ROOT-QUOTIENT.md`
- `certificates/P3-L3-GENERATOR-FROZEN-STATE-DEDUP.md`
- `certificates/P3-L3-GENERATOR-TERMINAL-CONSTRAINTS.md`
- `certificates/P3-L3-GENERATOR-FINAL-EDGE-DEDUP.md`
- `certificates/P3-L3-GENERATOR-EMPTY-FRONTIER-STOP.md`

Those files identify the exact function and line range, predicate, order and
tie behavior, full incoming state and downstream reads, four corrected-schema
obligations, and composition for one prune each.

## Exact transfer interface

The source carrier is the frozen six-field `_State`
`(root, loop_mask, class_mask, edge_mask, beta, delta)`. Each of the three
twocolour `kernel_catalog_s2.py` wrappers passes a `GeneratorSpec` to
`enumerate_kernels`, iterates every emitted `KernelRecord`, and reads
`selected_pairs()` before constructing path covers. No wrapper mutates or
projects `_State` before any of the nine source sites. The wrapper consumes
the emitted loop set, selected incidence set, beta, and delta represented in
`KernelRecord`; path-cover normalization occurs only afterward.

## Transfer obligations and composition

1. Initialization transfers because the byte-identical source constructs the
   same root states from the same `GeneratorSpec` fields.
2. Expansion closure transfers because every transition and resource test is
   in the hash-bound file, before wrapper control resumes.
3. Prune preservation transfers per linked certificate; no wrapper has an
   opportunity to alter the incoming state or same-site kept representative.
4. Acceptance transfers because the wrapper receives only the emitted
   `KernelRecord` and reads all structural fields covered by the linked
   terminal certificate.

RD-P04C through RD-P04G then certify the distinct downstream path-cover
prunes in `kernel_catalog_s2.py`. RD-P16 does not merge those sites and does
not replace any of the nine linked certificates.
