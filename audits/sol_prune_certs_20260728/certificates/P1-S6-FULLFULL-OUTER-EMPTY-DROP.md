# PRUNE CERTIFICATE — P1-S6-FULLFULL-OUTER-EMPTY-DROP

**Verdict:** FAILED  
**Severity:** confirmed under-generation; potential false zero  
**Category:** DIRECT, equivalently a failed SUB claim  
**Family status:** S6 full/full production family STOPPED at this site

## Identity and scope

- Frozen archive: `incoming/releases/s6_j2_x0_release.zip`
- Archive SHA-256:
  `2c82ac245b64b37b2cd6a56f802faa73b0879c7fecff916fd776c1810c77f1f4`
- Case producer: `s6_j2_x0_release/src/build_s7_all_data.py`, lines 11–16 and 25–44
- Consumer: `s6_j2_x0_release/src/fullfull_relaxed_scan.cpp`
- Failed predicates: `pre`, line 10; `post`, line 11
- Calls: `candidate`, lines 26–55, especially line 30 and lines 35–39
- Candidate handoff: `s6_j2_x0_release/run_all.py`, lines 48–57
- Owner: `cellclass:d4-l2j2-column`
- Exact cell/branch: `(e,l,s,Delta,j,x,beta)=(2,2,6,4,2,0,0)`,
  full/full two-component/two-block branch

Only scan-produced `(hi,ci)` rows reach `fullfull_exact_candidates`; the exact
second stage cannot add a row absent from this frontier.

## Incoming record and carrier

```text
Case { dh:int, dk:int, pat:string, rg[5] }
serialized Reg { n:int, ids[n]:category IDs, wl:int, wr:int, direct:int }
consumer Reg { cid:int, empty:bool }
Cat header { B:int, L:int, mode:int, nrecords:uint32 }
Rec {
  s:uint16, e:uint16,
  Mask { c0:uint64, c1:uint64, l0:uint64, l1:uint64, l2:uint64 }
}
search carrier {
  normalized H ports (A,z2,tau2(z2),tau2inv(A)),
  five chronological optional clean regions,
  used Mask, chronological K starts, K mandatory-support Mask,
  case index ci, normalized cut hi
}
```

The downstream scan reads both region fields, every record endpoint and mask
word, exact weights, K-start states and loop support, pattern order, `dh/dk`,
and `ci/hi`. The exact second stage additionally reads all serialized region
keys/weights/direct seams and every record field.

## Exact predicate, ties, and order

`pre` returns an empty vector when `r.empty`; `post` does the same. Production
order is builder, loader, `hi`, `ci`, `candidate`, then `pre(r0,A)` before DFS.
Thus every `r0`-empty case vanishes. At terminal depth, HKKH's last occurrence
is known H and `post(r4,source)` removes every `r4`-empty case. HHKK/HKHK use
the correctly empty-aware `afterUnknown`.

No tie choice exists. Later traversal and candidate replay cannot act on a
missing row. Because `tests` increments before the failed query, total test
counts conceal the loss.

## Required carrier relation and independent finite check

The required outer-empty record is the zero-support identity retaining the
appropriate boundary relation. The implementation instead asserts that the
entire case has no successor.

`receipts/check_outer_empty_layouts.py` independently enumerates the finite
universe without importing the release:

```text
all exact full/full layouts                  8,445
layouts per (word, one-empty position)          88
lost r0 rows: 3 * 88                           264
lost HKKH r4 rows                               88
total lost case rows                           352
lost normalized (hi,ci) configurations     253,440
```

## Four program-point obligations

1. **Initialization:** empty regions are valid and serialized as `n=0`.
2. **Expansion closure:** **fails** at `pre(empty)` and at HKKH
   `post(empty)`.
3. **Prune preservation:** **fails.** No final-kept same-site carrier replaces
   an omitted case, and no preceding invariant or bound proves it dead.
4. **Acceptance:** **fails for the scan-to-exact composition.** Exact replay
   receives only scan survivors and cannot restore missing `(hi,ci)` pairs.

## Composition and conclusion

The scan's relaxed masks and starts are irrelevant after its initial frontier
has become empty. The S6 full/full production certificate fails. An
empty-aware scan and fresh exact candidate replay are required before this
branch may support the cell zero.
