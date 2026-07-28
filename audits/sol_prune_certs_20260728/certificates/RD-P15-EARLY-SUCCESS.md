# PRUNE CERTIFICATE — RD-P15-EARLY-SUCCESS

Verdict: CERTIFIED

Category: DIRECT

Owners: all six Risk-D owner rows

## Exact frozen sites

Packed l2 s1 archive:

- member `s1_j2_x0_complete_release_v2/compact_one_search.cpp`, functions
  `exact1`, `solve1`, and `main`, lines 31-33. `solve1` returns true only
  after `exact1(mf)`, and `main` reports `FOUND` with status 2.
- member `s1_j2_x0_complete_release_v2/compact_two_all.cpp`, functions
  `finish`, `solveHHKK`, `solveHKHK`, `solveHKKH`, and `main`, lines 29-68.
  Each solver returns true only after `finish(mf)`, and `finish` is exact
  mask acceptance.

Packed l2 s2 archive:

- member `s2_j2_x0_complete_release/src/compact_one_complete.cpp`,
  functions `comp`, `exact1`, `solve1`, and `main`, lines 31-33;
- member `s2_j2_x0_complete_release/src/compact_two_complete.cpp`,
  functions `completeRec`, `finish`, `solveHHKK`, `solveHKHK`, `solveHKKH`,
  and `main`, lines 32-71;
- member `s2_j2_x0_complete_release/src/beta1_same_search.cpp`, function
  `main`, line 5, where `FOUND` follows the exact 120-class and 26-loop
  test.

S1 twocolour:

- `pro/theorems/s1_j2_two_colour_release/s1_j2_x1_two_colour.py`, function
  `search_case` and nested `walk`, lines 103-149. The terminal return at
  lines 124-130 follows `completion_ok`; returns at lines 139, 144, and 147
  only propagate that same terminal witness.
- `pro/theorems/s1_j2_two_colour_release/s1_j2_x1_one_colour.py`, function
  `run` and nested `dfs`, lines 102-127, contains no branch-dropping early
  success. Its leaf return at lines 116-117 is ignored by the caller at
  line 122, so every sibling is still enumerated.

S2 twocolour:

- `pro/theorems/s2_j2_x1_release/s2_j2_port_search.cpp`, functions
  `searchCase` and `main`, lines 75-100. The only true return follows the
  final `disj(pref,z)` at lines 80-81. Batch and direct modes return nonzero
  for a witness.

S3 twocolour:

- `pro/theorems/s3_j2_x1_release/s3_j2_search_full.cpp`, functions
  `search_case` and `main`, lines 74-124. The terminal true is line 87; the
  returns at lines 100, 106, and 111 propagate it; `main` reports `FOUND`
  with status 2 at line 122.
- `pro/theorems/s3_j2_x1_release/s3_j2_search_onehole.cpp`, functions
  `search_case` and `main`, lines 86-99. The terminal true follows final
  `partial_pass` at line 88; `main` reports `FOUND` with status 2 at line
  97.

S4 twocolour:

- `pro/theorems/s4_j2_maxsplit_release/s4_search_full.cpp`, functions
  `search_case` and `main`, lines 74-124, with the same explicit terminal
  and propagation positions just listed for this named file.
- `pro/theorems/s4_j2_maxsplit_release/s4_search_onehole.cpp`, functions
  `search_case` and `main`, lines 86-99, with the terminal and process
  status at lines 88 and 97.

## Exact predicate, order, and ties

The stop predicate is Boolean acceptance of the fully assembled visible
carrier under the owner-specific terminal function: exact full masks, exact
hidden-loop completion, s1 `completion_ok`, s2 final prefix-suffix
disjointness, or s3/s4 final mandatory-boundary pass. The stop occurs after
the last chronological region. Recursive true values only propagate that
same witness to the outer driver. There is no score or tie: the first
accepted witness in iteration order may be reported, but every accepted
witness refutes the ZERO claim.

## Full incoming state and all downstream reads

At the stop point the carrier is
`(owner, branch, case_or_geometry_id, shard_identity, ordered_anomaly_word,
both ordered port pairs, ordered five-region choices, class_mask[2],
loop_mask[3], mandatory_boundary_state, hidden_loop_count_or_completion)`.
The named terminal function has read every field that affects acceptance.
After true, the only reads are witness formatting, process status, and
parent fail-closed aggregation; there is no further mathematical search
state.

## Corrected-schema obligations

1. Initialization: case and shard loops begin normally and no early-success
   condition is consulted before a complete carrier exists.
2. Expansion closure: all expansion steps preceding the terminal witness are
   unchanged; a recursive true is returned only along the already accepted
   child path.
3. Prune preservation: the target proposition is emptiness. Once an accepted
   carrier exists, the proposition is false, so unvisited siblings cannot
   restore a ZERO result.
4. Acceptance: each cited leaf invokes its exact terminal predicate before
   returning true, and the outer process converts true to a visible
   `FOUND` result or nonzero status.

## Composition

RD-P06 through RD-P14 establish the ordered seams, support invariants,
mandatory obligations, and any exact terminal completion before this stop.
RD-P18 separately establishes that a global ZERO is accepted only when all
jobs complete; it treats every early witness status as failure of ZERO. This
certificate therefore authorizes witness propagation only, not missing-job,
exception, empty-frontier, or malformed-output success.
