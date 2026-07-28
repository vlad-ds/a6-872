# Risk-D prune inventory fragment — four assigned owners

Date: 2026-07-28

Scope is exactly:

- `cellclass:d4-l1s1j3-metric`
- `cellclass:d4-l1s2j3-f1pp`
- `cellclass:d4-l1s3j3-delta2`
- `cellclass:d4-l2j1-column`

This fragment is ordered by certificate severity. It inventories 52
certificates: one FAILED, two INSUFFICIENT, and 49 CERTIFIED.

## Owner accounting

| Owner | Local prune result | Exact boundary | Owner consequence |
|---|---|---|---|
| `cellclass:d4-l2j1-column` | **FAILED site; bounded replacement rescue** | `s1_full_hash.py` default-domain exact-complement join | Do not credit the distributed default invocation. The cell need not reopen while the direct four-singleton and intended 135-two-loop clean-room receipts remain bound. |
| `cellclass:d4-l1s2j3-f1pp` | **INSUFFICIENT** | beta-zero `h=3,J_good=1` 182,460-overlay sweep has no source/receipt | Keep the whole owner evidence-capped/open; beta-one and beta-zero h2 branches are separately certified. |
| `cellclass:d4-l1s3j3-delta2` | **INSUFFICIENT** | beta-zero packet-key substitution at `scan_packet_keys_chunk.py:33-34` | Fail-stop the digest-only packet-key family; keep the owner open/capped under exact semantics. |
| `cellclass:d4-l1s1j3-metric` | CERTIFIED | all inventoried production prune sites | Local prune preservation certified; no tier promotion and no global O5 discharge. |

## FAILED

### L2/J1 exact-complement hash default

| Site | Category | Certificate | Verdict |
|---|---|---|---|
| `s1_full_hash.py:10-29,31-68`: default `K=SING[0]+TWO[0]` applies an exact-complement lookup to four singleton kernels outside the proved two-loop domain | INV | [certificates/P1-L2J1-HASH-EXACT-COMPLEMENT-SCOPE.md](certificates/P1-L2J1-HASH-EXACT-COMPLEMENT-SCOPE.md) | **FAILED** |

**Exact STOP boundary:** stop only the `s1_full_hash.py` family at
`has_join`, lines 21–29, for the distributed default `[0,139)` invocation.
No later predicate, early return, aggregate, or output in `kernel` lines
31–63 receives proof credit from that invocation. Shared producers and
genuinely separate engines are not stopped.

**Bounded rescue:** the clean-room replay regenerates the intended
two-loop domain `[4,139)` and separately checks all four singleton kernels
with direct pairwise class/loop disjointness corresponding to
`s1_full_parallel.py`. The comparison receipt is
`replay_1/evidence/l2_j1/comparison.json`, SHA-256
`44ec7ea2139f9ff1a7ebb3922e2f43b651852084a94f1e8c186f14ea1f71084a`.
This rescues the cell result, not the failed program point.

## INSUFFICIENT

### L1/S2 unavailable h3 producer

| Site | Category | Certificate | Verdict |
|---|---|---|---|
| claimed beta-zero `h=3,J_good=1` direct sweep, 182,460 overlays | DIRECT | [certificates/P1-L1S2-H3-SWEEP-PRODUCER-GAP.md](certificates/P1-L1S2-H3-SWEEP-PRODUCER-GAP.md) | **INSUFFICIENT** |

There is no code-family tail to certify or stop because the producer,
incoming schema, predicates, shard ranges, and terminal readback are absent.
This is an initialization/coverage evidence gap. It is not evidence that this
branch used the Delta2 digest key. The archived h2 packet relaxation performs
direct per-overlay packet DFS without digest-key substitution, and beta one is
a separate exact completion-rectangle replay.

Certified independent l1s2 branches:

| Production prune | Category | Certificate |
|---|---|---|
| fixed-Lambda cover quotient | O7 | [certificates/P1-L1S2-COVER-QUOTIENT.md](certificates/P1-L1S2-COVER-QUOTIENT.md) |
| exact completion rectangle and beta-one group gate | INV/DIRECT | [certificates/P1-L1S2-COMPLETION-GROUP-GATE.md](certificates/P1-L1S2-COMPLETION-GROUP-GATE.md) |
| local maximum-matching cutoff | BND | [certificates/P1-L1S2-LOCAL-MATCHING-BOUND.md](certificates/P1-L1S2-LOCAL-MATCHING-BOUND.md) |
| local path-factor DFS and improper obligations | INV/BND/DIRECT | [certificates/P1-L1S2-LOCAL-PATH-FACTOR.md](certificates/P1-L1S2-LOCAL-PATH-FACTOR.md) |
| exact option dedup | SUB | [certificates/P1-L1S2-OPTION-DEDUP.md](certificates/P1-L1S2-OPTION-DEDUP.md) |
| exact source-row choice dedup | SUB | [certificates/P1-L1S2-CHOICE-DEDUP.md](certificates/P1-L1S2-CHOICE-DEDUP.md) |
| full DP-state normalization/dedup | SUB | [certificates/P1-L1S2-DP-STATE-DEDUP.md](certificates/P1-L1S2-DP-STATE-DEDUP.md) |
| DP successor source/component/resource gates | INV/BND | [certificates/P1-L1S2-DP-SUCCESSOR-GATES.md](certificates/P1-L1S2-DP-SUCCESSOR-GATES.md) |
| exact terminal exhaustion/dead-end handling | DIRECT | [certificates/P1-L1S2-DP-TERMINAL.md](certificates/P1-L1S2-DP-TERMINAL.md) |
| checkpoint skip in fail-closed wrapper composition | SUB/DIRECT | [certificates/P1-L1S2-CHECKPOINT-SKIP.md](certificates/P1-L1S2-CHECKPOINT-SKIP.md) |
| beta-zero h2 branch-shape gate | INV | [certificates/P1-L1S2-H2-BRANCH-SHAPE.md](certificates/P1-L1S2-H2-BRANCH-SHAPE.md) |
| h2 packet-column exact predicates | INV/DIRECT | [certificates/P1-L1S2-H2-PACKET-COLUMNS.md](certificates/P1-L1S2-H2-PACKET-COLUMNS.md) |
| h2 packet DFS resource/pivot cutoffs | BND/INV | [certificates/P1-L1S2-H2-PACKET-BOUNDS.md](certificates/P1-L1S2-H2-PACKET-BOUNDS.md) |
| h2 witness-only early return | DIRECT | [certificates/P1-L1S2-H2-EARLY-WITNESS.md](certificates/P1-L1S2-H2-EARLY-WITNESS.md) |

### L1/S3 digest-only packet-key identity

| Site | Category | Certificate | Verdict |
|---|---|---|---|
| `scan_packet_keys_chunk.py:33-34`: substitute full ordered 180x4 packet-owner key by SHA-256 digest and keep one example per digest | SUB | [certificates/P1-L1S3-PACKET-KEY-DIGEST-IDENTITY.md](certificates/P1-L1S3-PACKET-KEY-DIGEST-IDENTITY.md) | **INSUFFICIENT** |

**Exact STOP boundary:** stop the beta-zero digest-only family at
`scan_packet_keys_chunk.py:33`. Do not certify or use to rehabilitate that
family any later site in:

```text
scan_packet_keys_chunk.py:34-40
merge_packetkeys.py
solve_packet_keys_exact.py
packet_column_solver_exact.py
canonicalize_beta0A_survivors.py
test_beta0A_ports_one.py
run_beta0A_orbits.py
test_beta0C_ports_one.py
```

Those consumers receive a first example selected by digest, not a retained
full key with same-site equality proof. No collision or cell counterexample
was found; exact PM is simply unproved.

Unaffected sites before or outside that stopped family:

| Production prune | Category | Certificate |
|---|---|---|
| exact entered-cover recursion and full-tuple dedup | BND/INV/SUB | [certificates/P1-L1S3-ENTERED-COVER-ENUMERATION.md](certificates/P1-L1S3-ENTERED-COVER-ENUMERATION.md) |
| rigid beta-zero skeleton gate before key substitution | INV/DIRECT | [certificates/P1-L1S3-RIGID-SKELETON-GATE.md](certificates/P1-L1S3-RIGID-SKELETON-GATE.md) |
| independent beta-one full-kernel branch gate | INV/DIRECT | [certificates/P1-L1S3-BETA1-KERNEL-GATE.md](certificates/P1-L1S3-BETA1-KERNEL-GATE.md) |
| independent beta-one component-port DFS | INV/SUB/DIRECT | [certificates/P1-L1S3-BETA1-COMPONENT-PORTS.md](certificates/P1-L1S3-BETA1-COMPONENT-PORTS.md) |

## CERTIFIED

### L1/S1 J3 owner

All 17 inventoried sites are certified:

| Production prune | Certificate |
|---|---|
| clean extension | [certificates/P1-J3-CLEAN-EXTEND.md](certificates/P1-J3-CLEAN-EXTEND.md) |
| four-full endpoint wall | [certificates/P1-J3-FOURFULL-ENDPOINT.md](certificates/P1-J3-FOURFULL-ENDPOINT.md) |
| empty category | [certificates/P1-J3-EMPTY-CATEGORY.md](certificates/P1-J3-EMPTY-CATEGORY.md) |
| kernel loop-pair gate | [certificates/P1-J3-KERNEL-LOOPPAIR.md](certificates/P1-J3-KERNEL-LOOPPAIR.md) |
| kernel stratum | [certificates/P1-J3-KERNEL-STRATUM.md](certificates/P1-J3-KERNEL-STRATUM.md) |
| proper-only transition invariant | [certificates/P1-J3-PROPER-TRANSITION-ONLY.md](certificates/P1-J3-PROPER-TRANSITION-ONLY.md) |
| exact path covers | [certificates/P1-J3-PATH-COVER.md](certificates/P1-J3-PATH-COVER.md) |
| path-order normalization | [certificates/P1-J3-PATH-ORDER-NORMALIZE.md](certificates/P1-J3-PATH-ORDER-NORMALIZE.md) |
| kernel dedup | [certificates/P1-J3-KERNEL-DEDUP.md](certificates/P1-J3-KERNEL-DEDUP.md) |
| case resource gate | [certificates/P1-J3-CASE-RESOURCE.md](certificates/P1-J3-CASE-RESOURCE.md) |
| T4 layout bound | [certificates/P1-J3-T4-LAYOUT-BOUND.md](certificates/P1-J3-T4-LAYOUT-BOUND.md) |
| two-shape job partition | [certificates/P1-J3-TWO-SHAPE-JOB-DROP.md](certificates/P1-J3-TWO-SHAPE-JOB-DROP.md) |
| SK exchange | [certificates/P1-J3-SK-EXCHANGE.md](certificates/P1-J3-SK-EXCHANGE.md) |
| join caches | [certificates/P1-J3-JOIN-CACHES.md](certificates/P1-J3-JOIN-CACHES.md) |
| layout cache | [certificates/P1-J3-LAYOUT-CACHE.md](certificates/P1-J3-LAYOUT-CACHE.md) |
| direct joins | [certificates/P1-J3-DIRECT-JOINS.md](certificates/P1-J3-DIRECT-JOINS.md) |
| terminal early return | [certificates/P1-J3-TERMINAL-EARLY.md](certificates/P1-J3-TERMINAL-EARLY.md) |

The independent finite check is
`receipts/check_s1_j3_prune_universes.py` with expected output
`receipts/s1_j3_prune_universes.expected.json`; it passed.

### L2/J1 unaffected families and replacement surfaces

These certificates are outside the stopped hash-default tail:

| Production prune | Category | Certificate |
|---|---|---|
| clean chain exact budget/disjoint recursion | BND/INV | [certificates/P1-L2J1-CHAIN-BUDGET.md](certificates/P1-L2J1-CHAIN-BUDGET.md) |
| four-full endpoint mode | INV | [certificates/P1-L2J1-FOURFULL-MODE.md](certificates/P1-L2J1-FOURFULL-MODE.md) |
| transformed chain full-tuple dedup | SUB/O7 | [certificates/P1-L2J1-CHAIN-RECORD-DEDUP.md](certificates/P1-L2J1-CHAIN-RECORD-DEDUP.md) |
| exact ordered layout resources | BND/INV | [certificates/P1-L2J1-LAYOUT-RESOURCE.md](certificates/P1-L2J1-LAYOUT-RESOURCE.md) |
| exact masks and W3/W4 seams in direct engines | INV/DIRECT | [certificates/P1-L2J1-MASK-SEAM-FILTERS.md](certificates/P1-L2J1-MASK-SEAM-FILTERS.md) |
| one-hole mandatory support and overlap cap | INV/BND | [certificates/P1-L2J1-R1-MANDATORY-SUPPORT.md](certificates/P1-L2J1-R1-MANDATORY-SUPPORT.md) |
| exact five-field constraint dedup | SUB | [certificates/P1-L2J1-R1-CONSTRAINT-DEDUP.md](certificates/P1-L2J1-R1-CONSTRAINT-DEDUP.md) |
| exact deficient-tree expansion/two-path acceptance | INV/BND/DIRECT | [certificates/P1-L2J1-EXACT-TREE-EXPANSION.md](certificates/P1-L2J1-EXACT-TREE-EXPANSION.md) |
| s1 component path covers | INV/BND/SUB | [certificates/P1-L2J1-KERNEL-PATH-COVERS.md](certificates/P1-L2J1-KERNEL-PATH-COVERS.md) |
| kernel start normalization/full-record dedup | O7/SUB | [certificates/P1-L2J1-KERNEL-NORMALIZATION.md](certificates/P1-L2J1-KERNEL-NORMALIZATION.md) |
| empty-tail gate on a proved-empty live frontier | INV/DIRECT | [certificates/P1-L2J1-EMPTY-TAIL-UNREACHABLE.md](certificates/P1-L2J1-EMPTY-TAIL-UNREACHABLE.md) |
| s2 beta-one unicyclic local branch | INV/SUB/DIRECT/O7 | [certificates/P1-L2J1-BETA1-UNICYCLE.md](certificates/P1-L2J1-BETA1-UNICYCLE.md) |
| positive-witness early returns | DIRECT | [certificates/P1-L2J1-POSITIVE-EARLY.md](certificates/P1-L2J1-POSITIVE-EARLY.md) |
| clean-room exact shard/domain cover | DIRECT | [certificates/P1-L2J1-REPLAY-SHARD-COVER.md](certificates/P1-L2J1-REPLAY-SHARD-COVER.md) |

The new independent empty-tail regression covers 230 kernels and 16,560
live-order configurations, with zero carriers reaching the suspicious final
gate:

```text
receipts/check_l2j1_empty_tail.py
receipts/l2j1_empty_tail.expected.json
receipts/l2j1_empty_tail.receipt.json
receipts/l2j1_empty_tail.SHA256SUMS
```

## Ledger recommendations

1. **L1/S2 evidence gap.** Add or retain a gap row such as
   `gap:l1s2-h3-jgood1-source-replay`, tier `sketch`, stating that the exact
   182,460-overlay producer, immutable inputs, independently specified
   universe, disjoint shard cover, and terminal readback are required. Make
   `cellclass:d4-l1s2j3-f1pp` depend on it and keep the owner at `receipts`.
   Do not generalize the Delta2 digest defect to its separately archived h2
   or beta-one branches.
2. **L1/S3 exact-key gap.** Add
   `gap:l1s3-exact-packet-key-identity`, tier `sketch`, and a positive audit
   finding pointing to
   [certificates/P1-L1S3-PACKET-KEY-DIGEST-IDENTITY.md](certificates/P1-L1S3-PACKET-KEY-DIGEST-IDENTITY.md).
   Wire the gap directly to `cellclass:d4-l1s3j3-delta2`. Preferred repair:
   retain a canonical full-key encoding and compare full keys inside each
   digest bucket, then regenerate and replay the stopped tail. If campaign
   policy permits computational assumptions, an explicit collision-resistance
   assumption row is an alternative, but the owner must remain open/capped
   until one route is registered.
3. **L2/J1 failed default and rescue.** Add
   `defect:l2j1-s1-full-hash-default-scope` as a positive defect finding, but
   do not use it as support for the old invocation. Rewrite the owner evidence
   to consume the direct four-singleton receipt and the intended `[4,139)`
   two-loop clean-room receipt explicitly; require `--start 4` for retained
   hash invocations. The cell need not reopen under those bound replacement
   receipts, but the distributed default remains failed.
4. **Positive bundle rows.** A bundle for the fully certified L1/S1 sites and
   a bundle for the unaffected L2/J1 sites may be registered at tier `L`.
   They establish local corrected-schema prune preservation only and imply no
   owner promotion.
5. **No global discharge.** Preserve `gap:continuation-abstraction` and the
   campaign-wide O5/raw-to-packed obligation on all four owners. Do not clear
   the temporary prune gate or promote `rung:872` from this fragment.
