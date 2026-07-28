# PRUNE CERTIFICATE — RD-P13B-REQUIRED-INCIDENCE

Verdict: CERTIFIED

Category: INV

Owners: s3 and s4 twocolour

## Exact frozen sites

Function `processKernel`, selected-incidence construction at lines 18-25 and
guard `if(!sel[reqFlag]) return` at line 26, in:

- `pro/theorems/s3_j2_x1_release/onehole_port_catalog.cpp`;
- `pro/theorems/s4_j2_maxsplit_release/onehole_port_catalog.cpp`.

## Exact predicate, order, and ties

The exact predicate is membership of flag 600 in the complete selected flag
set. Every selected incidence is inserted before the test. Passing states are
not ranked or deduplicated at this site; there is no tie.

## Full state and all downstream reads

Incoming state contains the deficient incidence, full loop mask, complete
class mask, complete selected-flag Boolean array, and flag-to-edge map.
Downstream reads the required flag's edge index, all selected flags,
transition targets, and path endpoints. No selected support is erased here.

## Corrected-schema obligations

1. Initialization: lines 20-25 visit all five incidences of every selected
   loop and omit exactly the declared deficient incidence.
2. Expansion closure: every selected incidence is represented by its unique
   physical flag before membership is tested.
3. Prune preservation: RD-P13A has fixed an orbit representative whose
   normalized required incidence is selected. A state missing it is outside
   that normalized slice and has no accepted continuation within this slice.
4. Acceptance: RD-P13J later requires this exact edge index to be a path
   start before a port record is emitted.

## Composition

RD-P13A establishes the O7 slice. This guard is an exact invariant check
inside that slice, before RD-P13E transition choices and RD-P13J start
normalization. It performs no projection or representative choice of its
own.
