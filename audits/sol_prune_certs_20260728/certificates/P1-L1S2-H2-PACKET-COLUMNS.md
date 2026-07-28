# PRUNE CERTIFICATE — P1-L1S2-H2-PACKET-COLUMNS

**Verdict:** CERTIFIED  
**Category:** INV/DIRECT  
**Owner/scope:** `cellclass:d4-l1s2j3-f1pp`, beta-zero `h=2` relaxation

## Site and exact predicates

Immutable release `s2_beta0_h2_packet_release.zip`, SHA-256
`bbca59b10d0c977fc5429311c7953771515be663a36a808f04edaa9c519d8d1d3`.
Archive member
`h2_packet_release/source/packet_filter_s2_beta0_h2.cpp`:

- lines 94–110 emit a column only when all four packet loops have
  nonnegative, pairwise-distinct good-component owners;
- lines 80–90 reject reuse of a packet, a third use of an already duplicated
  owner, or creation of more than three duplicated owners;
- lines 53–60 accept at depth six only if all 21 owners occur, exactly three
  occur twice, and every selected packet contains exactly one duplicated
  owner.

Columns are stored by ascending packet ID; pivot-owner lists inherit that
order. Early `true` returns the first witness but zero requires exhaustion.

## Carrier and downstream reads

Incoming is the full 180-row tuple of four good-owner IDs, with `-1` for a
loop outside the good components. DFS state is
`(used_owner_mask,twice_owner_mask,used_packet_mask,depth,selected columns)`.
The branch consumes only existence of a six-column packet solution; no
physical-port witness is used to prove zero.

## Four obligations

1. Initialization: every packet row is tested; every valid four-distinct-good
   row becomes one column.
2. Expansion: each compatible unused column containing the chosen pivot is
   tried.
3. Prune: a row with an absent/repeated owner cannot be a four-good-component
   packet; packet reuse and owner multiplicity beyond two violate the equality
   pattern; more than three duplicated owners cannot return to exactly three.
4. Acceptance: the terminal equalities are exactly the packet relaxation's
   necessary ownership conditions.

Because this is a relaxation of physical routes, proving no packet solution
is a direct obstruction; it cannot discard a physical completion.
