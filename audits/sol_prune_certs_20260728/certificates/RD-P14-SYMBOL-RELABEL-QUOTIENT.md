# PRUNE CERTIFICATE — RD-P14-SYMBOL-RELABEL-QUOTIENT

**Verdict:** CERTIFIED  
**Category:** O7  
**Owners:** all six Risk-D owner rows

## Quotient

Kernel/catalogue producers normalize one designated physical start to
`123456`. Consumers compute the unique symbol permutation sending that start
to the requested port and transport every ordered port, rotation-class bit,
and loop bit. Representative code:

- `compact_two_all.cpp:14-18`;
- `s2_j2_port_search.cpp:44-47`;
- `kernel_catalog_s2.py:78-101`; and
- `s3_j2_search_onehole.cpp:43-57`.

## Full state and downstream reads

The quotient acts on the complete downstream state:
ordered physical ports, class mask, loop mask, W3/W4 relation, and boundary
loop/class ownership. It does not quotient chronology, anomaly colour, or
deficiency.

## O7 proof and evidence

Symbol relabeling is a bijection of the 720 permutations and induces
bijections of rotation classes and marked loops while preserving overlap
weight and incidence. Thus every rejected orbit member maps to a unique
normalized carrier, and inverse transport reconstructs its entire future
language.

All four program-point obligations commute with the action: initial records
normalize, expansion and every local predicate are equivariant, the
normalized carrier is retained, and acceptance is invariant.

Independent finite evidence is the task-B equivariance receipt over all 720
symbol maps, 518,400 point images, 3,110,400 successor and predecessor
edges, and 103,680 loop-support images. The audited universe is defined from
the design action, not emitted by these producers.

