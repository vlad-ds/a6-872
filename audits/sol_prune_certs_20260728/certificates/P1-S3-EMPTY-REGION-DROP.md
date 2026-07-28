# PRUNE CERTIFICATE — P1-S3-EMPTY-REGION-DROP

**Verdict:** FAILED  
**Severity:** confirmed under-generation; potential false zero in the frozen producer  
**Category:** DIRECT  
**Family status:** S3 residual-forest producer STOPPED at this site

## Identity and scope

- Source: `replay_2/s3/reverse_10_hkkh_emit.cpp`
- Bound frozen archive: `incoming/releases/s3_j2_x0_complete_release.zip`,
  SHA-256
  `f3b106cc027ae08ff7f91877fbfe31a216a4d9ce9ab781c379e2ff3885faaeeb`
- Function: `search_case`
- Prune: lines 387–391
- Owner: `cellclass:d4-l2j2-column`
- Exact cell: `(e,l,s,j,x,beta)=(2,2,3,2,0,0)` with the ledger's displayed
  coordinate `(2,2) s=3, Delta=7, j=2, x=0`
- Branch: HKKH rich residual-state production, including
  `(d_H,d_K)=(1,0)`

The source iterates the five chronological regions in array order and returns
on the first empty region:

```cpp
for (const Region &region : current.regions)
    if (region.empty) return false;
```

This executes before canonical-start creation, record-option construction,
the `valid` predicate, DFS, or `emit`. There is no tie-breaking.

## Full incoming and emitted state

Incoming:

```text
Case { dh:int, dk:int, pattern:string, regions[5] }
Region { category:int (-1 when empty), empty:bool }
Record {
  start:uint16, exit:uint16,
  class masks c0,c1,
  loop masks l0,l1,l2,
  omission_count:uint8, omissions[7]:uint16
}
```

If retained, downstream construction reads chronological slot occupancy,
category IDs, record start/exit, all five masks, omission IDs/count, `dh`,
`dk`, ordered H/K starts/counts, and immutable W3, class, loop, and
loop-to-class tables.

The packed emitted schema is the 65-byte `Output` at lines 68–75:

```text
c0,c1,l0,l1,l2
omissions[7]
h0,h1,k0,k1
omission_count, dh, dk
```

## Required carrier claim

For prune preservation, every live raw empty-region case would need another
final-kept same-site carrier with an including continuation language, or a
proof that every such case is dead before production.

Neither condition holds. The incoming invariant “all five regions are
nonempty” is false.

## Independent finite evidence

The universe was specified by the independent empty-aware axis-case
enumeration, not by the producer under test:

- 1,290 HKKH empty layouts at `(d_H,d_K)=(1,0)`;
- 86,524 shard-local emitted rows;
- 77,632 globally unique packed states;
- SHA-256
  `9374ac0ffe39bcde4248a6391589a8dab23b34ab74db02c202aabd3c59f2907f`;
- 5,614 states absent from the frozen rich database.

All three HHKK/HKHK/HKKH empty-pattern universes independently produce the
same 77,632-state union. The exact forest replacement checked that full union
to zero:

```text
states          77,632
root trials    164,802
nodes          784,034
masks    2,937,978,004
valid                0
```

Evidence:

- `audits/sol_gaps_task_b_20260728/REPORT.md`, lines 150–204;
- `replay_2/s3/AXIS_EMPTY_REVERSE_REPORT.md`;
- `task1_producer_replay_20260728/REPORT.md`.

## Four program-point obligations

1. **Initialization:** the independent case universe includes empty-region
   layouts, so the production incoming frontier is not complete after this
   prune.
2. **Expansion closure:** **fails.** At least 5,614 concrete successor states
   have no emitted carrier in the frozen rich database.
3. **Prune preservation:** **fails.** The code drops each empty-region case
   without a final-kept dominator or a dead-state proof.
4. **Acceptance:** the later empty-aware exact forest establishes the branch
   zero, but it does not retroactively repair this production path.

## Composition

The prune precedes all state-level validity checks. No later deduplication or
exact consumer can recreate a case that never emitted a state. Equality of
the three final pattern-state unions is useful replacement evidence but is not
a certificate for the failed predecessor prune.

## Conclusion

The production prune is uncertifiable and demonstrably under-generating.
The mathematical S3 branch survives only on the superseding empty-aware
enumeration and exact-forest receipt. No ledger promotion should be based on
the frozen rich producer.
