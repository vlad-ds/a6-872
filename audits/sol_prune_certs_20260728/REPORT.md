# Sol-C round-2 prune-certification report

**Date:** 2026-07-28  
**Audit directory:** `superperm_n6/audits/sol_prune_certs_20260728/`  
**Mutation boundary:** no ledger, production source, release package, or
campaign proof artifact was edited. This directory contains specifications,
certificates, and receipts only.

## Outcome

Tasks 2 and 3 are complete under the fail-closed rule. The final bundle has:

- 208 certificate documents;
- 190 source-bound, per-site CERTIFIED documents;
- 6 FAILED certificates;
- 7 INSUFFICIENT certificates;
- 5 non-verdict INDEX documents whose children carry the per-site verdicts.

Among the 15 Risk-D-wired owner classes, 11 have locally certified prune
inventories, 2 remain insufficient, and 2 contain failed program points with
explicitly bounded replacement or reopen consequences. Every owner retains
`gap:continuation-abstraction`; this audit establishes local prune
preservation, not the global raw-to-packed forward simulation O5.

Task 1 remains PENDING because no Sol-A round-2 report was relayed or found.
The recorded filesystem snapshot is not treated as a conformance verdict.

## FAILED certificates

### 1. S5 full/full drops valid empty outer regions

`certificates/P1-S5-FULLFULL-OUTER-EMPTY-DROP.md`

The frozen scanner returns an empty candidate vector for `pre(empty)` and
for the HKKH terminal `post(empty)`. An independently specified finite
universe finds 896 omitted case rows, equal to 645,120 normalized `(hi,ci)`
configurations. No later exact stage can restore a carrier that never enters
the handoff.

**Consequence:** the S5 portion of
`cellclass:d4-l2j2-column` is reopened. It needs an empty-aware scanner and a
fresh complete replay.

### 2. S6 full/full has the same outer-empty loss

`certificates/P1-S6-FULLFULL-OUTER-EMPTY-DROP.md`

The scanner omits 352 valid case rows, equal to 253,440 normalized
configurations. The exact second stage receives only scan survivors.

**Consequence:** the S6 portion of
`cellclass:d4-l2j2-column` is reopened and requires the same class of repair
and replay.

### 3. Generic R0/R1 completeness metadata is type-confused

`certificates/P1-R0R1-COMPLETE-TYPE-GATE.md`

`bool(meta["complete"])` accepts the JSON string `"false"` as true. With an
empty candidate stream the generic tool returns `UNSAT`.

**Consequence:** stop the generic R0/R1 family and narrow
`tool:r0r1-filter` to hash-bound inputs whose sidecars contain the JSON
boolean `true`, or add and discharge a schema gap. The five staged l3
s5-s9 sidecars were read back as actual booleans with value `true`, so this
defect alone does not reopen those five historical outputs.

### 4. L2/J1 default applies an exact-complement invariant out of scope

`certificates/P1-L2J1-HASH-EXACT-COMPLEMENT-SCOPE.md`

The distributed `s1_full_hash.py` default `[0,139)` includes four singleton
kernels, but the exact class-complement lookup is proved only for the 135
two-loop kernels `[4,139)`.

**Consequence:** the default invocation is failed and receives no proof
credit. The cell result is separately rescued by direct checking of all four
singletons and a clean-room replay of the intended two-loop stratum. This
rescues the cell, not the failed program point.

### 5. Frozen S3 producer removes every case with an empty region

`certificates/P1-S3-EMPTY-REGION-DROP.md`

**Consequence:** the frozen S3 family stops at that point. The mathematical
cell may consume only the registered empty-aware recut, not the failed
artifact.

### 6. Frozen S4 loader corrupts variable-arity positional cases

`certificates/P1-S4-CASE-ARITY-STREAM-DROP.md`

**Consequence:** the frozen S4 family stops at that point. The mathematical
cell may consume only the registered positional recut.

## INSUFFICIENT evidence

### L1/S2 `h=3,J_good=1` sweep is uninspectable

`certificates/P1-L1S2-H3-SWEEP-PRODUCER-GAP.md`

The claimed 182,460-overlay sweep has no archived producer source, immutable
input manifest, carrier schema, shard receipt, or terminal readback. Its
four program-point obligations cannot be checked. The separately archived
beta-zero h2 and beta-one branches are certified but do not cover this gap.

### L1/S3 packet-key substitution retains only a SHA-256 digest

`certificates/P1-L1S3-PACKET-KEY-DIGEST-IDENTITY.md`

The beta-zero rigid-overlay pipeline replaces the full ordered packet-owner
key with its digest and keeps only the first example per digest. It never
retains or equality-checks the full canonical key before merge and solve.

**Consequence:** stop the digest-only chain at
`scan_packet_keys_chunk.py:33`. This is not a discovered collision or a
demonstrated cell counterexample; exact same-site substitution is unproved.

### Five R0/R1 sites halted after the failed terminal gate

The following receive no positive credit until the generic type gate is
repaired and the family is re-swept:

- `certificates/P4-R0-CLEAN-OVERLAP-GATES.md`;
- `certificates/P4-R0-PORT-WEIGHT-GATE.md`;
- `certificates/P4-R1-SCHEMA-SUPPORT-GATES.md`;
- `certificates/P4-R1-OWNERSHIP-COLLISION-GATES.md`;
- `certificates/P4-R1-OMEGA-BOUND.md`.

Provider-specific generation prunes and adapter-specific early exits below
`r0_r1_known_adapters` were not continued after fail-stop.

## CERTIFIED surfaces

The 190 per-site positive certificates cover:

- all inventoried J3 prunes for `cellclass:d4-l1s1j3-metric`;
- the inspectable beta-zero h2 and beta-one L1/S2 branches;
- the pre-digest and independent beta-one L1/S3 branches;
- the unaffected and clean-room-rescued L2/J1 branches;
- all four low-s l3 Risk-D owners, with 23 corrected-schema certificates;
- packed l2 s1/s2 and s1-s4 twocolour consumers;
- active S7/S8 `(2,2),j=2` column paths;
- the l3 residual, metric, s9, s10, s11, and shared kernel-generator paths.

Earlier bundled files were converted into five explicit indexes. Their
prunes are represented by one-site children: six S9 full-tree sites, ten S10
two-path-cover sites, eight packed-kernel sites, eleven one-hole port sites,
and nine transferred general-kernel sites. O7 symbol, path-label, color, and
reversal quotients are marked O7 rather than O6.

No active dominance or antichain pass was found beyond exact-equality
deduplications in the inventoried families. Non-semantic diagnostic sample
caps and fail-closed manifest/schema assertions are listed in the fragments
but are not counted as mathematical prunes.

## Receipt readback

| Check | Result |
|---|---|
| S5/S6 independent outer-empty universe | PASS; 896 and 352 omitted rows |
| R0/R1 malformed completeness negative control | PASS; reproduces the unsafe generic `UNSAT` |
| s1/J3 independent finite universes | PASS |
| L2/J1 independent empty-tail regression | PASS; 230 kernels, 16,560 configurations, zero preterminal carriers |
| low-s l3 independent bounds/layout/schema receipt | PASS; 462 resource cases and 40 catalogue scans |
| bounded general-kernel conformance | PASS; 10,219,660 assignments, 423 strata, symmetric difference zero; broken-rule control misses 3,456 |
| full 720-symbol task-B equivariance audit | PASS; regenerated output byte-identical to the registered receipt |

The local receipt commands and output details are in `EXECUTION_LOG.md`.
Production zero logs and author verifiers are not relabelled as independent
checks merely because they execute successfully.

## Sol-A Task-1 cross-check

No Sol-A round-2 report was present. The conditional record is
`TASK1_SOL_A_ROUND2_CROSSCHECK.md`.

The snapshot found the package-side split rows but not the matching campaign
rows; both ledgers retained `gap:port-theorem-sketch` at `sketch` with the
non-consumption note; campaign and package P4 checker hashes matched;
campaign `MATH.md` had the corrected `eta_rev`; and no Claim 8 registration
was found. These are observations of a possibly in-progress mutation and are
not a per-item verdict. When the report arrives, all four rows, five
dependency edits, the hidden `lemma:block-packet` edge, checker
synchronization, `eta_rev`, and Claim 8 status must be refreshed and checked.

## Ledger edit specification and tier consequences

`LEDGER_EDIT_SPEC.md` is specification only; Sol-A remains the sole writer.
Its blocking recommendations are:

1. add positive defect findings plus repair gaps for S5 and S6, and mark
   those cells reopened;
2. make S3/S4 consume only their registered recuts;
3. narrow or repair the generic R0/R1 interface;
4. reject the L2/J1 distributed default and bind the two rescue surfaces;
5. add direct gaps for the missing L1/S2 h3 producer and L1/S3 exact packet
   key;
6. register source-bound certificate bundles only against their exact owner
   rows.

Recommended shared Risk-D bundles remain at `L`, with no owner promotion.
The high-l3 and S7/S8 bundles may be registered at `V-orch` only for their
exact hash-bound scopes. No positive row may remove
`gap:continuation-abstraction`, clear O5, or promote `rung:872`.

## Deliverables

- `PRUNE_INVENTORY.md`: complete severity-ordered registry plus all 15
  Risk-D owner rows;
- `certificates/`: one-site certificates and five explicit indexes;
- `receipts/`: executed independent checks and expected JSON;
- `LEDGER_EDIT_SPEC.md`: exact mutation and readback instructions for Sol-A;
- `TASK1_SOL_A_ROUND2_CROSSCHECK.md`: conditional pending record;
- `SHA256SUMS`: final non-AppleDouble bundle manifest.
