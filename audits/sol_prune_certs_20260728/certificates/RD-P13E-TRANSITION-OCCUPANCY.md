# PRUNE CERTIFICATE — RD-P13E-TRANSITION-OCCUPANCY

Verdict: CERTIFIED

Category: INV

Owners: s3 and s4 twocolour

## Exact frozen sites

Function `processKernel`, transition construction at lines 28-35 and
candidate-cover occupancy tests at lines 52-56, in:

- `pro/theorems/s3_j2_x1_release/onehole_port_catalog.cpp`;
- `pro/theorems/s4_j2_maxsplit_release/onehole_port_catalog.cpp`.

## Exact predicate, order, and ties

For each retained proper edge and each selected improper chord, lines 53 and
55 reject the partial choice iff the source already has an outgoing target
or the target already has an incoming source. Every non-omitted proper edge
and every chosen chord is processed. Proper-edge and chord order can only
detect the same collision earlier; all collision-free choices pass and there
is no tie.

## Full state and all downstream reads

Incoming state includes every selected incidence, the complete proper
successor array, complete improper chord list, the chosen chord subset, and
the chosen omitted-proper-edge set. The predicate constructs full `out` and
`in` arrays. Downstream reads every entry to count starts, detect cycles,
prove spanning, and derive terminal endpoints.

## Corrected-schema obligations

1. Initialization: all `out` and `in` entries are `-1`.
2. Expansion closure: every required proper link and every selected improper
   chord is offered exactly once.
3. Prune preservation: a directed path cover has outdegree and indegree at
   most one. Once a partial choice assigns a second outgoing or incoming
   link, remaining links cannot remove the collision.
4. Acceptance: only collision-free complete `out` and `in` arrays reach the
   exact start, acyclicity, and spanning tests.

## Composition

RD-P13F independently fixes the total link count by the number of omitted
proper edges. This occupancy invariant is checked while that complete choice
is materialized and before RD-P13G through RD-P13I.
