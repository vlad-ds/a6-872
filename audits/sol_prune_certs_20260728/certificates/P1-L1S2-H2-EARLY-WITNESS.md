# PRUNE CERTIFICATE — P1-L1S2-H2-EARLY-WITNESS

**Verdict:** CERTIFIED  
**Category:** DIRECT  
**Owner/scope:** `cellclass:d4-l1s2j3-f1pp`, beta-zero `h=2` relaxation

## Exact site, order, and acceptance boolean

Immutable release `s2_beta0_h2_packet_release.zip`, SHA-256
`bbca59b10d0c977fc5429311c7953771515be663a36a808f04edaa9c519d8d1d3`.
Archive member
`h2_packet_release/source/packet_filter_s2_beta0_h2.cpp`:

- `PacketSearch::run`, lines 94–110, constructs columns in ascending packet
  order, appends each column ID to the ascending owner lists, and returns the
  exact boolean `rec(0,0,{},0)`;
- `PacketSearch::rec`, lines 51–91, chooses an uncovered pivot owner with
  minimum compatible-column count, breaking ties by ascending owner ID, then
  visits `by_owner[pivot]` in its stored ascending packet/column order;
- lines 53–60 return `true` only at depth six when all 21 owner bits are set,
  exactly three owners are duplicated, and every selected packet contains
  exactly one duplicated owner;
- line 88 returns `true` immediately after the first child returns `true`;
  exhaustion returns `false` at line 91;
- main line 215 binds `bool yes = search.run(tuple)`. Lines 217–220 are the
  sole semantic read: `yes` increments `packet_feasible`; `false` increments
  `packet_zero`. At most 100 true examples are retained for diagnostics.

## Full DFS carrier and downstream reads

The concrete carrier at the early-return program point is:

```text
(
  overlay=(cover_index,keep_mask,owner_bits),
  owner_tuple[180][4],
  immutable cols[]=Column(packet_id,owners_21bit_mask),
  immutable by_owner[21]=ordered column-ID lists,
  used_owners_21bit_mask,
  twice_owners_21bit_mask,
  used_packets=PacketMask(uint64[3]),
  depth in 0..6,
  solution=ordered selected column-ID stack,
  chosen pivot owner,
  current ordered candidate position,
  child_result=true
)
```

The continuation after line 88 reads none of the omitted sibling branches.
It propagates only the boolean `true` through ancestor calls to
`PacketSearch::run`; main reads only `yes` to update the two exhaustive
overlay counters and the diagnostic example list. Neither witness count,
lexicographically least witness, remaining candidates, nor `solution` content
is read by the negative conclusion.

## Four obligations

1. Initialization: the DFS begins once for every branch-shape overlay.
2. Expansion: until a witness is found, all compatible pivot columns are
   searched.
3. Prune: branches after a found witness are irrelevant to the existential
   acceptance boolean for that same overlay; `true OR x == true`.
4. Acceptance: the boolean is true exactly after the terminal predicate at
   lines 53–60 succeeds, and it is used only to classify that overlay as
   packet-feasible. An overlay is counted in `packet_zero` only after the DFS
   exhausts and returns `false`.

The frozen receipts report zero feasible overlays, so no early-success return
was used to establish the negative result.
