# PRUNE CERTIFICATE — RD-P13A-REQUIRED-LOOP-DEFECT

Verdict: CERTIFIED

Category: O7

Owners: s3 and s4 twocolour

## Exact frozen sites

Function `main`, initialization of every deficient incidence at lines 87-89,
and function `processKernel`, required-loop/defect guard at lines 16-17, in
both exact files:

- `pro/theorems/s3_j2_x1_release/onehole_port_catalog.cpp`;
- `pro/theorems/s4_j2_maxsplit_release/onehole_port_catalog.cpp`.

The files are hash-identical with SHA-256
`838a78a0d1c6bcb1acc94922e43660e9bfd19e82bd4c328c2deebb59f59d9439`.

## Exact predicate, order, and ties

For fixed normalized constants `reqLoop=120` and `reqClass=0`, line 17
rejects a completed loop set when it omits `reqLoop` or when the unique
missing incidence is `(reqClass,reqLoop)`. All other deficient-incidence and
loop-set choices pass. Outer `(D,miss)` order is immaterial; no tie is
selected inside the admitted normalized slice.

## Full state and all downstream reads

Incoming state is
`(deficient_loop D, missing_class missC, loop_mask, deterministic class_mask,
loop_count)`. Downstream reads every selected incidence, derives proper and
improper transitions, enumerates complete two-path covers, and reads the
normalized required incidence again when fixing the first path start.

## Corrected-schema obligations

1. Initialization: lines 87-89 enumerate all 144 deficient loops and all
   five possible missing classes before normalization.
2. Expansion closure: every connected loop-set extension for each raw root is
   produced before the guard.
3. Prune preservation: every accepted physical one-hole component has a
   selected path-start incidence; the full 720-symbol relabeling action sends
   one such incidence to `(reqClass,reqLoop)`. The independently checked
   equivariance action preserves deficiency, transitions, and acceptance.
4. Acceptance: later normalization reconstructs all physical orientations
   from the admitted representative's first start.

## Composition

This orbit-slice guard precedes transition construction. RD-P13B checks the
required selected flag, and RD-P13J later requires it to be a path start.
The certificate relies on the independent all-720 equivariance receipt and
does not claim literal enumeration of every relabeling here.
