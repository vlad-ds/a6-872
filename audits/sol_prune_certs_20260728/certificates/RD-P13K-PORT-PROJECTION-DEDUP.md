# PRUNE CERTIFICATE — RD-P13K-PORT-PROJECTION-DEDUP

Verdict: CERTIFIED

Category: SUB / DIRECT

Owners: s3 and s4 twocolour

## Exact frozen sites

The exact projection type and set are `Port(e1,s2,e2)` and
`set<Port> ports` at lines 13-14; insertion is line 63; output and binary
serialization are lines 102-103, in:

- `pro/theorems/s3_j2_x1_release/onehole_port_catalog.cpp`;
- `pro/theorems/s4_j2_maxsplit_release/onehole_port_catalog.cpp`.

The consumers are:

- `pro/theorems/s3_j2_x1_release/s3_j2_search_onehole.cpp`, functions
  `kernels_uncached` and `kernels`, lines 43-57, and `partial_pass`, lines
  59-84;
- `pro/theorems/s4_j2_maxsplit_release/s4_search_onehole.cpp`, the same
  named functions at lines 43-57 and 59-84.

## Exact predicate, order, and ties

After fixing the first start, the stored key is exactly the ordered triple
`(first_path_exit, second_path_start, second_path_exit)`. `set<Port>` keeps
one record under exact lexicographic equality of all three 16-bit IDs.
Source support, defect identity, and internal cover are intentionally not
stored. Set order affects serialization only; equal triples have no extremal
tie.

## Full state and all downstream reads

Before projection the state contains
`(D,missC,loop_mask,class_mask,selected_edges,proper_links,improper_links,
complete_ordered_two_path_cover,e1,s2,e2)`. The consumers read only the
three stored IDs, relabel them from a requested first start, derive mandatory
boundary-loop and block-start obligations from those physical ports, and
then run a support-free one-hole search. They never read the erased exact
kernel support or internal cover.

## Corrected-schema obligations

1. Initialization: every complete normalized cover passing RD-P13A through
   RD-P13J offers its exact triple to the set.
2. Expansion closure: every normalized triple is inserted; exact duplicates
   differ only in fields deliberately outside the consumer interface.
3. Prune preservation: equal triples are behaviorally equal for every
   downstream read. Erasing exact hidden support is an over-approximation:
   the consumer admits at least every concrete component represented by the
   triple, so it cannot manufacture a false ZERO.
4. Acceptance: downstream acceptance uses the triple and reconstructed
   mandatory obligations only; no erased field is consulted.

## Composition

This is the last catalogue operation, after all exact cover predicates.
RD-P12 certifies the downstream one-hole mandatory/omega bounds applied to
the relaxed carrier. RD-P08 separately certifies the consumer's exact port
cache; it does not strengthen this projection.
