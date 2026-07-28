# PRUNE CERTIFICATE — RD-P13C-CONNECTED-LOOP-ATTACHMENT

Verdict: CERTIFIED

Category: INV

Owners: s3 and s4 twocolour

## Exact frozen sites

Function `main`, next-level construction at lines 93-97, especially
`if(popint(loopCM[l],st.second)!=1)continue` at line 95, in:

- `pro/theorems/s3_j2_x1_release/onehole_port_catalog.cpp`;
- `pro/theorems/s4_j2_maxsplit_release/onehole_port_catalog.cpp`.

## Exact predicate, order, and ties

A previously unused full loop is attached iff its five-class support
intersects the current selected class mask in exactly one class. Every one of
the 144 loop IDs is tried. Passing loop IDs are retained subject only to the
separate exact-state dedup in RD-P13D. Enumeration order is irrelevant and
there is no score or tie here.

## Full state and all downstream reads

Incoming state is
`(D,missC,loop_mask,class_mask,current_loop_count)`, with the class mask equal
to the union of selected loop incidences minus the one defect. The expansion
forms exact `nl` and `nc`. Downstream reads both masks to continue
attachments, reconstruct every selected edge, and enumerate transitions and
covers.

## Corrected-schema obligations

1. Initialization: the root is the deficient loop with its one missing
   incidence at lines 87-89.
2. Expansion closure: every unused loop is tested at every level from one
   through five loops.
3. Prune preservation: adding a full five-incidence loop to a connected
   beta-zero incidence tree preserves connected beta zero exactly when it
   shares one selected class. Zero shares disconnect; two or more introduce
   incidence-cycle rank, and later additions cannot remove that defect.
4. Acceptance: every loop set passed to `processKernel` is a connected
   one-hole beta-zero incidence tree.

## Composition

This is the only loop-attachment predicate. RD-P13D deduplicates equal
completed next states after `nl` and `nc` are formed. Transition and cover
predicates occur only after the loop set is complete.
