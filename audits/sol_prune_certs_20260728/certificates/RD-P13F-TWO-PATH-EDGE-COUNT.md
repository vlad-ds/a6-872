# PRUNE CERTIFICATE — RD-P13F-TWO-PATH-EDGE-COUNT

Verdict: CERTIFIED

Category: BND

Owners: s3 and s4 twocolour

## Exact frozen sites

Function `processKernel`, chord-subset and omitted-proper-edge enumeration at
lines 43-50 and 65-68, in:

- `pro/theorems/s3_j2_x1_release/onehole_port_catalog.cpp`;
- `pro/theorems/s4_j2_maxsplit_release/onehole_port_catalog.cpp`.

## Exact predicate, order, and ties

For a chosen improper-chord subset of size `cc`, the source sets
`omit=cc+1` and enumerates every combination of exactly that many of the
`m=n-1` proper baseline edges. The resulting link count is exactly
`(n-1)-(cc+1)+cc=n-2`. Every chord subset and every exact-size omission set
is tried. No extremal combination or tie is selected.

## Full state and all downstream reads

Incoming state is the complete proper Hamiltonian baseline, complete
improper chord list, chosen chord bitmask, vertex count `n`, and complete
proper-edge position range. Downstream reads the exact retained link set to
form `out` and `in`, identify two starts, traverse both paths, and emit both
port pairs.

## Corrected-schema obligations

1. Initialization: the proper baseline has exactly `n-1` links and the chord
   subset size is computed exactly.
2. Expansion closure: the recursive combination generator visits every
   proper-edge omission set of size `cc+1`.
3. Prune preservation: a spanning forest of exactly two directed paths on
   `n` vertices has exactly `n-2` links. Any other omission cardinality is
   outside the requested two-path stratum.
4. Acceptance: RD-P13G through RD-P13I recheck the structural meaning of the
   exact count before serialization.

## Composition

This exact-cardinality enumeration precedes RD-P13E's materialized occupancy
test and the complete-cover leaf predicates. It neither assumes nor replaces
the two-start, acyclicity, or spanning certificates.
