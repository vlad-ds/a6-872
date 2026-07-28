# Risk-D low-s l3 prune inventory fragment

Date: 2026-07-28

Scope:

- `cellclass:d4-l3s1-metric`
- `cellclass:d4-l3s2`
- `cellclass:d4-l3s3`
- `cellclass:d4-l3s4`

## Failed certificates

None. No family STOP was triggered.

The sealed inventory contains 23 CERTIFIED certificates: 18 executable
prune/dedup/cache/quotient sites (`05`–`22`), four declared proof reductions
with exact frozen proof members and owning consumer entries (`01`–`04`), and
one declared proof projection tied to an exact executable relaxed-join mode
(`23`). There are zero FAILED and zero INSUFFICIENT certificates. Every
certificate now declares its exact frozen archive member, function/line
range, keep/drop predicate and order, complete incoming carrier, all
future-read fields, and production-order composition.

## Insufficient evidence and non-prune exceptions

No production prune site in this assigned family is left insufficient.
Three receipt-portability points do not change that verdict:

1. The unmodified s1 archive verifier is not directly portable on this Mac:
   stock Python 3.9 stops at its use of `int.bit_count`, while Homebrew
   Python reaches compilation and Apple clang rejects `bits/stdc++.h`.
   The existing include-only portable replay binary executed the full search
   with exit 0 and reproduced 968 kernels, 609,987 kernel/layout cases,
   785,876 middle records, 307,920 side records, 368 complement lookups, and
   zero matches. This is a verifier-build limitation, not a semantic prune.
2. Fresh s3/s4 extraction created AppleDouble `._*.bin` files whose names
   matched the verifiers' catalogue globs. Removing only those resource-fork
   files from this audit's owned scratch extraction made both shipped
   verifiers pass. The release archives and canonical campaign files were
   not changed.
3. The new independent receipt was made stock-Python portable by replacing
   `int.bit_count()` with `bin(value).count("1")`. The exact stock command
   `/usr/bin/python3 check_risk_d_l3_low_invariants.py | cmp -
   risk_d_l3_low_invariants.expected.json` passes with exit 0 under
   Python 3.9.6.

The finite receipt checks independently specified layout and resource-bound
universes plus serialized carrier invariants. It is not an independent
regeneration of every catalogue or a second full implementation of every
search.

## Certified owner verdicts

| Owner | Current own tier | Certified production envelope | Verdict |
|---|---|---|---|
| `cellclass:d4-l3s1-metric` | `receipts` | beta-zero T2, `d=0..4`; exact-complement consumer | CERTIFIED, canonical scope |
| `cellclass:d4-l3s2` | `receipts` | external beta-one zero; beta-zero U2/T2, `d=0..5` | CERTIFIED, canonical scope |
| `cellclass:d4-l3s3` | `V-orch` | external beta-one zero; 15 beta-zero T2/U2/L4 branches | CERTIFIED, canonical scope |
| `cellclass:d4-l3s4` | `receipts` | external beta-one zero; 16 beta-zero T2/U2/V2/W2 branches | CERTIFIED, canonical scope |

The s1 row ID and stale statement retain the historical word `metric`, but
its registered `dead_for` is correctly canonical-only. The local proper-only
transition invariant is label-equivariant; the whole cell nevertheless
remains canonical because the repeated-component reduction consumes the
H2-prime/canonical form.

## Certificate inventory

| Certificate | Site | Category | Scope | Verdict |
|---|---|---|---|---|
| `certificates/RD-L3L-01-SINGLETON-SPLIT-CAPACITY.md` | singleton-split exclusion | BND/DIRECT, proof reduction | s1–s4 | CERTIFIED |
| `certificates/RD-L3L-02-ANOMALY-DEFICIENCY-CAPACITY.md` | anomaly deficiency cap | BND, proof reduction | s1–s4 | CERTIFIED |
| `certificates/RD-L3L-03-SURPLUS-SHAPE-ENVELOPE.md` | anomaly/clean surplus shapes | INV/DIRECT, proof reduction | s1–s4 | CERTIFIED |
| `certificates/RD-L3L-04-BETA-BRANCH-DISPATCH.md` | beta branch partition | INV/DIRECT, proof dispatch | s1–s4 | CERTIFIED |
| `certificates/RD-L3L-05-CLEAN-CHAIN-RESOURCE-BOUNDS.md` | chain depth/budget feasibility | BND | s1–s4 | CERTIFIED |
| `certificates/RD-L3L-06-CLEAN-CHAIN-DISJOINTNESS.md` | clean class/loop conflicts | INV | s1–s4 | CERTIFIED |
| `certificates/RD-L3L-07-CLEAN-CHAIN-RECORD-DEDUP.md` | complete clean-record equality | SUB | s1–s4 | CERTIFIED |
| `certificates/RD-L3L-08-LAYOUT-CAPACITY-AND-EMPTY-REGIONS.md` | ordered layouts and empty regions | BND/DIRECT | s1–s4 | CERTIFIED |
| `certificates/RD-L3L-09-ORIENTED-LIST-CACHES.md` | before/between/after caches | SUB | s1–s4, production order | CERTIFIED |
| `certificates/RD-L3L-10-JOIN-PORT-AND-DISJOINTNESS.md` | join boundary/support gates | INV/DIRECT | s1–s4 | CERTIFIED |
| `certificates/RD-L3L-11-EXACT-COMPLEMENT-LOOKUP.md` | exact class complement | INV/DIRECT | s1; s2 U2; s3 L4; s4 W2 | CERTIFIED |
| `certificates/RD-L3L-12-JOIN-PROJECTION-INDEX.md` | post-boundary class/loop index | SUB/DIRECT | exact branches | CERTIFIED |
| `certificates/RD-L3L-13-POSITIVE-EARLY-STOP.md` | witness-only early return | DIRECT | s1–s4 | CERTIFIED |
| `certificates/RD-L3L-14-CATALOGUE-ROOT-QUOTIENT.md` | first-start/root normalization | O7 | s1–s4 canonical | CERTIFIED |
| `certificates/RD-L3L-15-CATALOGUE-STATE-DEDUP.md` | generator frontier equality | SUB | s2–s4 | CERTIFIED |
| `certificates/RD-L3L-16-CATALOGUE-RESOURCE-BOUND.md` | deficiency/beta interval | BND | s2–s4 | CERTIFIED |
| `certificates/RD-L3L-17-CATALOGUE-CONNECTED-ATTACHMENT.md` | tree/rank attachment | INV/DIRECT | s1–s4 | CERTIFIED |
| `certificates/RD-L3L-18-CANONICAL-REMOVABLE-LOOP.md` | unique streamed parent | DIRECT/SUB | s3 L4; s4 L5 | CERTIFIED |
| `certificates/RD-L3L-19-METRIC-TRANSITION-TARGET-DEDUP.md` | equal successor target | SUB | s2–s4 | CERTIFIED |
| `certificates/RD-L3L-20-PATH-COVER-FEASIBILITY.md` | exact directed path cover | INV/BND/DIRECT | s1–s4 | CERTIFIED |
| `certificates/RD-L3L-21-CATALOGUE-OBSERVABLE-DEDUP.md` | full serialized-record equality | SUB | s1–s4 | CERTIFIED |
| `certificates/RD-L3L-22-S1-PROPER-ONLY.md` | unreachable improper transition | INV | s1 only | CERTIFIED |
| `certificates/RD-L3L-23-HIDDEN-DECORATION-RELAXATION.md` | support-free clean decoration | DIRECT/SUB, proof projection plus executable | s2 T2; s3 T2/U2; s4 T2/U2/V2 | CERTIFIED |

No production dominance or antichain pass exists beyond the exact-equality
deduplications above.

## Full interfaces and production order

The audited interfaces are:

1. metric-kernel state:
   `(root,loop_mask,class_mask,edge_mask,beta,delta)` or the equivalent
   fixed-root C++ state whose complete edge mask determines the other fields;
2. normalized catalogue record:
   `(p0,u1,a2,u2,class_mask[120],loop_mask[144])`, with `p0=123456`;
3. clean-chain record:
   `(start,exit,class_mask[120],loop_mask[144])`;
4. ordered layout:
   three `(budget,component_count)` region specifications, including the
   empty identity when both values are zero;
5. join carrier:
   anomaly ports/masks, the three oriented clean lists, accumulated complete
   masks, and the exact or relaxed branch mode.

Production order is structural/beta dispatch, catalogue generation,
normalization and full-record dedup, ordered layout generation, clean-chain
generation/dedup, oriented-list caching, boundary/support joins, exact
complement where applicable, and terminal acceptance. Each certificate is
composed against the invariant established by the preceding sites.

The s2–s4 `before` cache omits its formal target from the key, but every
production call uses the sole normalized target `A=123456`; the certificate
is explicitly tied to that call-order invariant. Reuse with another target
would require a wider key.

## Independent receipt and replay readback

The new receipt consists of:

- `receipts/check_risk_d_l3_low_invariants.py`
- `receipts/risk_d_l3_low_invariants.expected.json`

It uses neither production layout generators nor the production
resource-bound predicate to define those two test universes. Results:

- 462 resource-bound triples, zero differences from a fresh dynamic-program
  reachability oracle;
- exact ordered layout counts:
  s1 `[1806,972,453,159,33]`,
  s2 `[1452,769,333,108,24,6]`,
  s3 `[1164,585,240,75,18]`,
  s4 `[909,438,171,45]`;
- explicit empty outer and middle fibres: s1 `18/2`, s2 `10/2`, s3 `10/2`,
  s4 `6/0` in the first two deficiency strata;
- 40 serialized catalogues scanned for normalized first port, port bounds,
  high-bit cleanliness, exact support cardinalities, and full-record
  uniqueness;
- all eight shared s3/s4 T2/U2 catalogue files byte-identical.

Shipped verifier readback:

- s2: `all_passed=true`, 1,060 T2 records, 30,462 U2 records, five
  independently regenerated catalogues, whole cell empty;
- s3: `all_passed=true`, 15 branches, 705,944 catalogue records,
  250,666,902 configurations, 1,419 replay shards, 154 load-bearing shards,
  2,795 side pairs, zero residuals;
- s4: `all_passed=true`, 16 branches and layout counts
  `[909,438,171,45]`.

The s2 generic generator is byte-identical to the source covered by the
existing conformance receipt at SHA-256
`95af13d90374c627e5b78ae1beca44ee010847baeb21f03656bc85d6fc39164b`.

## Negative inventory and boundaries

- Empty regions are genuine live cases and are retained as identity records;
  the separate frozen l2 j2 empty-region failures do not propagate here.
- Exact complement is used only when the visible anomaly consumes all
  surplus. Other branches erase hidden clean decoration as a superset
  relaxation, so they cannot create a false zero.
- Catalogue loaders' schema/hash assertions and shard-contiguity checks are
  fail-closed integrity guards. Diagnostic counters and side-choice ordering
  do not remove semantic carriers.
- There is no early-zero exit and no arbitrary representative selection.
- These certificates establish local program-point prune preservation. They
  do not establish the campaign-wide raw-to-packed forward simulation O5.

## Ledger edit specification

Sol-A should add one bundle row:

```text
id: cert:riskd-l3-low-prunes-20260728
kind: lemma
tier: L
scope: the four owner rows listed at the top of this fragment, canonical
statement: Every inventoried low-s l3 production prune satisfies the
           corrected program-point SUB/INV/BND/DIRECT obligations; global
           symbol quotients are marked O7. This is local PM evidence only.
```

The bundle should cite this fragment, all 23 `certificates/RD-L3L-*.md`
certificates, the
two-file independent receipt, the existing kernel-generator conformance
receipt, and the hash-bound release/replay evidence above. Add a direct
dependency from each of the four owner rows to the bundle.

**Tier consequence: no promotion.** Use `L` for the shared bundle because
the independent receipt is bounded and does not second-implement every
consumer. Preserve the existing owner tiers (`receipts`, `receipts`,
`V-orch`, `receipts`) and preserve
`gap:continuation-abstraction` on all four. Do not remove the temporary
campaign-wide prune gate until the complete cross-family inventory, including
stopped families, is wired and read back.
