# PRUNE CERTIFICATE — P1-S5-FULLFULL-OUTER-EMPTY-DROP

**Verdict:** FAILED  
**Severity:** confirmed under-generation; potential false zero  
**Category:** DIRECT, equivalently a failed SUB claim  
**Family status:** S5 full/full production family STOPPED at this site

## Identity and scope

- Frozen archive: `incoming/releases/s5_j2_x0_release.zip`
- Archive SHA-256:
  `fff5aaa7a89a62cfb3f2748aa0f0dabd7545ca0734edd2c459bcb34c4eabe888`
- Case producer: `s5_j2_x0_release/src/build_s5_all_data.py`, lines 11–16 and 25–44
- Consumer: `s5_j2_x0_release/src/fullfull_relaxed_scan_s5.cpp`
- Failed predicates: `pre`, line 10; `post`, line 11
- Calls: `candidate`, lines 26–55, especially line 30 and lines 35–39
- Proof driver: `s5_j2_x0_release/run_all.py`, lines 27–31
- Owner: `cellclass:d4-l2j2-column`
- Exact cell/branch: `(e,l,s,Delta,j,x,beta)=(2,2,5,5,2,0,0)`,
  full/full two-component/two-block branch

There is no later exact full/full stage on this proof path.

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

The generated region arity is exactly zero or one. Collapsing that arity into
`Reg` is not itself the failure. Empty regions are deliberately serialized.

Downstream reads `Reg.empty/cid`; every `Rec` endpoint and mask field; exact
weights; every K start and its boundary loop; H/K full support; pattern order;
case `dh/dk`; and `ci/hi`.

## Exact predicate, ties, and order

```cpp
vector<int> pre(Reg const&r,int target) {
    vector<int> o;
    if (r.empty) { return o; }
    ...
}
vector<int> post(Reg const&r,int source) {
    vector<int> o;
    if (r.empty) return o;
    ...
}
```

Actual order is builder, loader, `hi` ascending, `ci` ascending, `candidate`,
then `pre(r0,A)` before any DFS. An empty `r0` therefore produces no carrier.
At terminal depth, HKKH ends in known H and calls `post(r4,source)`, so an
empty `r4` also produces no carrier. HHKK/HKHK end in unknown K and correctly
use the identity returned by `afterUnknown`.

There is no tie choice. The later DFS order is unreachable after an empty
initial vector. The `tests` counter increments before `pre`, so its aggregate
value does not prove expansion.

## Required carrier relation and independent finite check

An empty clean slot represents the identity record: no endpoints of its own,
zero support mask, and a direct weight-three seam at an internal site. At an
outer site it must likewise retain the relevant incoming or outgoing boundary.
Returning the empty vector instead asserts that the whole case is dead.

`receipts/check_outer_empty_layouts.py` independently specifies the finite
universe from the declarative capacity table, exact resource equations, three
colour words, and four-full endpoint wall. It imports no release code or data.
For S5 it obtains:

```text
all exact full/full layouts                 21,960
layouts per (word, one-empty position)         224
lost r0 rows: 3 * 224                          672
lost HKKH r4 rows                              224
total lost case rows                           896
lost normalized (hi,ci) configurations     645,120
```

The total agrees with the frozen proof's declared universe, but the independent
per-position partition exposes cases hidden by the aggregate `tests` count.

## Four program-point obligations

1. **Initialization:** empty regions are valid and explicitly serialized as
   `n=0`; the incoming invariant does not require all five regions nonempty.
2. **Expansion closure:** **fails** at `pre(empty)`, and separately at
   `post(empty)` for HKKH.
3. **Prune preservation:** **fails.** There is no final-kept same-site
   representative, invariant proof, or universal bound for an omitted case.
4. **Acceptance:** **fails for this production zero.** The omitted carriers
   never reach exhaustion or acceptance.

## Composition and conclusion

No later mask check, K-start relaxation, ordering, or early acceptance can
recreate a zero initial frontier. The S5 full/full production certificate
fails. The family requires an empty-aware outer identity implementation and a
fresh exhaustive replay before it may support the cell zero.
