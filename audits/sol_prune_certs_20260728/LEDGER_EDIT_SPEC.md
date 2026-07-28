# Ledger edit specification for Sol-A

**Authority:** specification only. This audit did not edit either ledger.

The specification separates a proved defect finding from the unresolved
premise that must propagate to a cell. A positive-tier “defect” row is
evidence that the defect exists; it must not be used as though it supported
the old zero. Reopening is represented by a gap/repair row or a narrowed cell
statement.

## 1. Blocking edits

### 1.1 S5 full/full outer-empty loss

Add:

```text
id: defect:s5-fullfull-outer-empty-drop
kind: lemma
tier: V-orch
statement: The frozen S5 full/full relaxation maps a valid empty outer
           clean region to no carrier. An independent declarative universe
           contains 896 omitted case rows, or 645,120 normalized (hi,ci)
           configurations.
receipts:
  audits/sol_prune_certs_20260728/
    certificates/P1-S5-FULLFULL-OUTER-EMPTY-DROP.md
  audits/sol_prune_certs_20260728/
    receipts/outer_empty_layouts.expected.json
```

Add an unresolved premise:

```text
id: gap:s5-fullfull-outer-empty-repair
tier: sketch
statement: An empty-aware S5 full/full scan and fresh exhaustive replay over
           every exact case/cut pair are required; no such replacement
           receipt is currently registered.
```

The S5 portion of `cellclass:d4-l2j2-column` must depend on that gap. Because
the current row combines six cells, the preferred edit is to split it into
per-s or repaired/unrepaired rows. Until then, add the gap to the combined row
and state that S5 is reopened. Do not count S5 as dead from the frozen scan.

### 1.2 S6 full/full scan-to-exact loss

Add:

```text
id: defect:s6-fullfull-outer-empty-drop
kind: lemma
tier: V-orch
statement: The frozen S6 full/full candidate scan omits 352 valid case rows,
           or 253,440 normalized (hi,ci) pairs. The exact second stage
           receives only scan survivors and cannot restore them.
receipts:
  audits/sol_prune_certs_20260728/
    certificates/P1-S6-FULLFULL-OUTER-EMPTY-DROP.md
  audits/sol_prune_certs_20260728/
    receipts/outer_empty_layouts.expected.json
```

Add `gap:s6-fullfull-outer-empty-repair` at `sketch`, with an empty-aware scan,
complete handoff, and fresh exact replay as its discharge condition. Wire it
to the S6 cell or, pending a row split, to
`cellclass:d4-l2j2-column`. State that S6 is reopened.

### 1.3 Generic R0/R1 completeness type gate

Add:

```text
id: defect:r0r1-complete-type-gate
kind: lemma
tier: V-orch
statement: r0_r1_plugin accepts the JSON string "false" as a true
           completeness witness and returns UNSAT for an empty stream.
receipts:
  audits/sol_prune_certs_20260728/
    certificates/P1-R0R1-COMPLETE-TYPE-GATE.md
  audits/sol_prune_certs_20260728/
    receipts/r0r1_complete_type_confusion.expected.json
```

Narrow `tool:r0r1-filter` to the five hash-bound frozen inputs whose sidecars
encode JSON boolean `true`, or add `gap:r0r1-complete-schema` as a dependency
of the generic interface. The repair condition is:

```text
meta["complete"] is True
```

plus JSON-schema/type validation, a malformed-sidecar negative suite, and
readback that `candidate_count` is an integer rather than a coercible string.
The generic tool must not remain V-orch under its current broad statement.

This defect alone does not reopen the staged l3 s5–s9 outputs: all five bound
sidecars currently use the JSON boolean `true`. Their exact hashes must stay
attached if Sol-A chooses the narrow historical statement.

## 2. Historical defects with registered replacements

Add or update evidence rows for:

- `defect:s3-empty-region-drop`, pointing to
  `P1-S3-EMPTY-REGION-DROP.md`;
- `defect:s4-positional-loader`, pointing to
  `P1-S4-CASE-ARITY-STREAM-DROP.md`.

Do not use the frozen S3/S4 artifacts as closure premises. The replacement
paths are already described by `finding:sol-recut-r1`. Split or rewrite the
S3/S4 portions of `cellclass:d4-l2j2-column` so they directly consume the
empty-aware/positional recuts. The current combined row does not list
`finding:sol-recut-r1` among its direct dependencies and should be corrected.

These historical defect rows may be V-orch findings without lowering the
replacement cells; the replacement dependency, not the failed artifact,
must carry the mathematical zero.

### 2.1 L2/J1 hash default crosses its proved scope

Add:

```text
id: defect:l2j1-s1-full-hash-default-scope
kind: lemma
tier: V-orch
statement: The distributed s1_full_hash.py default [0,139) applies an
           exact-complement prune to four singleton kernels although that
           invariant is proved only for the 135 two-loop kernels [4,139).
receipts:
  audits/sol_prune_certs_20260728/
    certificates/P1-L2J1-HASH-EXACT-COMPLEMENT-SCOPE.md
  replay_1/evidence/l2_j1/comparison.json
```

Do not credit the distributed default invocation. The cell need not reopen
while the bound independent receipt continues to cover both replacement
surfaces: direct pairwise-disjoint checking of all four singletons and the
regenerated `[4,139)` two-loop hash stratum. Rewrite the owner note and
artifact pointers so `cellclass:d4-l2j1-column` consumes those two explicit
receipts, and require `--start 4` in any retained hash-driver invocation.

### 2.2 L1/S2 missing `h=3,J_good=1` sweep producer

Add:

```text
id: gap:l1s2-h3-sweep-provenance
kind: gap
tier: sketch
statement: The asserted beta-zero h=3,J_good=1 sweep of 182,460 overlays has
           no archived source, immutable input manifest, exact carrier
           schema, or replay receipt, so its prune obligations cannot be
           checked.
receipts:
  audits/sol_prune_certs_20260728/
    certificates/P1-L1S2-H3-SWEEP-PRODUCER-GAP.md
```

Add this gap as a direct dependency of `cellclass:d4-l1s2j3-f1pp`. The
certified beta-zero `h=2` and beta-one branches do not discharge it. Remove
the gap only after the exact source and immutable inputs are archived, the
182,460-carrier universe is independently specified, and a fail-closed
terminal replay is registered.

### 2.3 L1/S3 digest-only packet-key substitution

Add:

```text
id: gap:l1s3-packet-key-exactness
kind: gap
tier: sketch
statement: The beta-zero rigid-overlay pipeline merges packet carriers by a
           SHA-256 digest while retaining and solving only the first example;
           it does not retain or compare the full canonical key, so exact
           same-site substitution is unproved.
receipts:
  audits/sol_prune_certs_20260728/
    certificates/P1-L1S3-PACKET-KEY-DIGEST-IDENTITY.md
```

Wire the gap directly to `cellclass:d4-l1s3j3-delta2` and fail-stop the
digest-key chain at `scan_packet_keys_chunk.py:33`. Do not credit the later
merge, packet-column, orbit, or physical-port stages until full canonical
keys are retained and equality-checked inside each digest bucket and the
whole chain is replayed. This finding is an exact-certificate gap, not a
demonstrated SHA-256 collision or cell counterexample.

## 3. Positive certificate rows

Register bundle rows rather than one ledger row per implementation `if`.
Every bundle statement must name its certificate index and must not claim
more than prune preservation.

### 3.1 L3 generator/residual bundle

```text
id: cert:prunes-l3-generator-residual-20260728
tier: V-orch
scope: l3 s5-s11 production paths enumerated in L3_INVENTORY_FRAGMENT.md
statement: Every inventoried production prune in the named l3 paths
           satisfies the corrected program-point carrier obligations.
```

Depend on the audit inventory, all per-site certificates, and the bounded
kernel-generator conformance receipt. Add the row to the affected l3 cells or
to `tool:r0r1-filter` only for the source paths it actually covers. It does
not close provider completeness or the failed generic sidecar gate.

No tier promotion follows for a cell already at V-orch; this row makes the
previously implicit prune premise explicit.

### 3.2 S7/S8 column bundle

```text
id: cert:prunes-l2j2-s7s8-20260728
tier: V-orch
scope: (2,2), j=2, s=7,8 production paths
statement: Every active S7/S8 production prune, cache, early stop, and O7
           quotient in COLUMN_INVENTORY_FRAGMENT.md is certified.
```

Wire only to split S7/S8 cell rows, or to the combined column in addition to
the S5/S6 repair gaps. The bundle does not rehabilitate any stopped S3–S6
family and does not by itself close `gap:continuation-abstraction`.

### 3.3 Risk-D consumer bundles

Register these source-bound rows at `L`:

```text
id: cert:riskd-l1s1-j3-prunes-20260728
owners:
  - cellclass:d4-l1s1j3-metric
scope: the 17 P1-J3 per-site certificates

id: cert:riskd-l1s2-inspectable-prunes-20260728
owners:
  - cellclass:d4-l1s2j3-f1pp
scope: beta-one and beta-zero h2 per-site certificates only
additional dependency:
  - gap:l1s2-h3-sweep-provenance

id: cert:riskd-l1s3-unaffected-prunes-20260728
owners:
  - cellclass:d4-l1s3j3-delta2
scope: entered-cover, pre-digest skeleton, and independent beta-one sites
additional dependency:
  - gap:l1s3-packet-key-exactness

id: cert:riskd-l2j1-prunes-20260728
owners:
  - cellclass:d4-l2j1-column
scope: unaffected per-site certificates plus the direct four-singleton and
       intended [4,139) clean-room rescue surfaces; excludes the failed
       distributed default

id: cert:riskd-l3-low-prunes-20260728
owners:
  - cellclass:d4-l3s1-metric
  - cellclass:d4-l3s2
  - cellclass:d4-l3s3
  - cellclass:d4-l3s4
scope: 23 RD-L3L per-site certificates, canonical

id: cert:riskd-packed-twocolour-prunes-20260728
owners:
  - cellclass:d4-l2s1j2-metric
  - cellclass:d4-l2s2j2-column-end
  - cellclass:d4-s1j2-twocolour
  - cellclass:d4-s2j2-twocolour
  - cellclass:d4-s3j2-twocolour
  - cellclass:d4-s4j2-twocolour
scope: RD-P one-site certificates and the nine transferred general-kernel
       certificates listed in RISK_D_TWOCOLOR_FRAGMENT.md
```

Every statement must say that it establishes local corrected-schema prune
preservation only. The L1/S2 and L1/S3 positive rows are deliberately
partial and cannot mask their direct gaps. The L2/J1 row must name both
rescue surfaces rather than the failed default invocation.

These rows establish per-site prune preservation (the corrected O6/PM
obligation). They do **not** establish raw-to-packed forward simulation O5.
Therefore `gap:continuation-abstraction` stays open at its current tier and
remains a dependency of all 15 wired owner rows.

The fifteenth Risk-D owner, `cellclass:d4-l2j2-column`, is handled by the
split S3-S8 column instructions in sections 1.1, 1.2, 2, and 3.2. Do not
attach the S7/S8 positive bundle to S5/S6 as a substitute for their repair
gaps.

## 4. Insufficient R0/R1 sites

The five halted local sites in `R0R1_INVENTORY_FRAGMENT.md` receive no
positive certificate row and no tier credit. Restart their certification only
after the terminal type gate is repaired. Do not infer their soundness from
the existing acceptance test.

## 5. Required readback

After Sol-A edits:

1. validate both campaign and proof-package ledgers;
2. verify all new IDs and exact direct dependency edges in both copies;
3. recompute effective tiers and list every row whose tier changed;
4. show that S5 and S6 no longer count as proved dead until repaired;
5. show S3/S4 consume only the registered recuts;
6. run every certificate receipt and compare byte-for-byte to expected JSON;
7. bind the final `SHA256SUMS`;
8. confirm no positive certificate row removes or weakens
   `gap:continuation-abstraction`.
