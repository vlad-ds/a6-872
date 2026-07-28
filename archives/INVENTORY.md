# The 21 release archives

`SHA256SUMS.txt` in this directory binds 21 zip files by hash. The files themselves are
not in git; `verify/fetch_archives.py` retrieves and hash-checks them, and
`src/verify_release_archives.py` re-runs five of them from the staged zips.

This file says, for each one, **what it supports**. That is the question a reader actually
needs answered and the one a checksum cannot answer.

**Sizes are measured from the staged files whose hashes match `SHA256SUMS.txt`**, so they
are bound to those exact bytes. The 21 total **127,099,494 bytes**.

**What a passing verifier means.** Each archive's own `verify_release.py` is the producing
thread's code checking the producing thread's frozen logs and binaries. A pass proves a
checksum binding and internal consistency. **It is not an independent replay of the
enumeration.** Where an outside party did replay the enumeration from source, the last
column says so. `AUDIT.md` is the authority on tiers.

---

## The table

Cells are written `(e,l) s=... j=... x=...`. "Own verifier" is the archive's shipped
`verify_release.py`.

| archive | sha256 | bytes | supports | own verifier |
|---|---|---:|---|---|
| `block_packet_sharp_audit_release.zip` | `b4c9d8cc80ac` | 14,246 | `lemma:block-packet` (BP), and through it `cellclass:d4-delta1-exactboundary`, 2 cells: `(3,1) s=4 j=3` and `(2,2) s=9 j=2` | **PASS**, plus a direct replay of all 2,880 cut/`q` cases returning `0, 720, 720, 0`, total 1,440 |
| `s1_j2_x0_complete_release.zip` | `d60e93782109` | 3,802,756 | `cellclass:d4-l2s1j2-metric`, 1 cell: `(2,2) s=1 j=2 x=0` | **PASS**; two reproducibility defects, a regenerated `.pyc` checksum mismatch and a Python-order rewrite of `T2_d0..3` that the shipped verifier misses |
| `s1_j2_x0_complete_release_v2.zip` | `68161b1770f2` | 3,745,452 | the same cell: the re-cut manifest for `cellclass:d4-l2s1j2-metric` | **PASS** (re-run here), reproducing `compact_records = 58,047`, `matrix_jobs = 60`, `viable_pairs = 20`, `one_component_zero` |
| `s2_j2_x0_complete_release.zip` | `8225cc4b4b45` | 4,467,740 | `cellclass:d4-l2s2j2-column-end`, 1 cell: `(2,2) s=2 j=2 x=0` | **PASS** |
| `s3_j2_x0_complete_release.zip` | `f3b106cc027a` | 5,057,000 | one cell of `cellclass:d4-l2j2-column`: `(2,2) s=3 j=2 x=0` | **PASS**, verifier and deep checker. **This is the one cell an outside replay withheld**: the deep searches replay only against frozen state databases whose source tables are absent |
| `s4_j2_x0_release.zip` | `93a7e8e14ca3` | 202,066 | one cell of `cellclass:d4-l2j2-column`: `(2,2) s=4 j=2 x=0` | **PASS**, but the frozen one-colour loader parses none of its 260 cases, so its published `systems = 0` and `pairs = 0` are invalid. The zero survives on a corrected replacement search: 9,292,356 systems, 438,564 partial pairs, 0 complete quads |
| `s5_j2_x0_release.zip` | `fff5aaa7a89a` | 1,636,597 | one cell of `cellclass:d4-l2j2-column`: `(2,2) s=5 j=2 x=0` | **PASS**, but the published 711,536,400-orientation aggregate double-counts retry shards; the exact disjoint cover is 711,244,800, and the zero survives |
| `s6_j2_x0_release.zip` | `2c82ac245b64` | 59,430 | one cell of `cellclass:d4-l2j2-column`: `(2,2) s=6 j=2 x=0` | **PASS** |
| `s7_j2_x0_release.zip` | `2a13c2a96947` | 2,008,366 | one cell of `cellclass:d4-l2j2-column`: `(2,2) s=7 j=2 x=0` | **PASS** |
| `s8_j2_x0_release.zip` | `acd664129971` | 620,203 | one cell of `cellclass:d4-l2j2-column`: `(2,2) s=8 j=2 x=0` | **PASS**; `run_all.py` raises `KeyError: 'all_passed'` after its children complete, an orchestration defect, not an unexecuted search |
| `s9_j2_x0_release.zip` | `e6a1a6e95d59` | 98,306 | the `(2,2) s=9 j=2 x=0` cell of `cellclass:d4-delta1-exactboundary`, by a route that does **not** use BP. It is the only external check BP has | **PASS**, full search pipeline: 75 full/full layouts, three full/one-hole words, 1,365,120 `HKKH` orientations, reversal |
| `l2_j1_column_release.zip` | `88658bc9fd30` | 148,188 | `cellclass:d4-l2j1-column`, 3 cells: `(2,2) j=1 x=1` at `s = 3, 2, 1` | **ships no `verify_release.py`.** Replayed directly instead, deepest treatment of the fifteen, every advertised scalar reproduced, 120/120 comparisons |
| `s1_j3_x0_complete_release.zip` | `ae33f12857c5` | 530,877 | `cellclass:d4-l1s1j3-metric`, 1 cell: `(3,1) s=1 j=3 x=0` | **PASS**. Its own history is the campaign's cautionary tale: the inherited clean-chain catalogue omitted 13 valid categories, every provisional zero was discarded and the `B <= 4` universe rebuilt from first principles |
| `s2_beta0_h2_packet_release.zip` | `bbca59b10d0c` | 84,692 | the `beta = 0` H2-packet branch of `cellclass:d4-l1s2j3-f1pp`, 1 cell: `(3,1) s=2 j=3 x=0` | **PASS**. **Branch only, not the cell.** The `beta = 1` closure was an unavailable scratch run, since replaced by a fresh source replay outside this archive; the `beta = 0`, `h = 3`, `J_good = 1` sweep of 182,460 overlays still has no archived source, receipt or second replay |
| `delta2_l1_exact_boundary_portable_release.zip` | `d37d91016ba1` | 3,528,840 | `cellclass:d4-l1s3j3-delta2`, 1 cell: `(3,1) s=3 j=3 x=0` | **PASS**, verifier and `--full-c`. Portability defect: all 27 `CHECKSUMS.sha256` targets are absolute `/mnt/data` paths, and nine source files hardcode a sandbox path, so the shipped `--full-c` path is broken as distributed |
| `six_hole_j1_release.zip` | `d3aeab146a3e` | 33,391 | `cellclass:d4-sixhole-j1`, 1 cell: `(2,2) s=4 Delta=6 j=1 x=1`; and, through the five-hole source it embeds, `cellclass:d4-fivehole-j1`, 1 cell: `(2,2) s=5 Delta=5 j=1 x=1` | **ships no verifier**, and the driver writes a hard-coded `/mnt/data` path and aborts as shipped. A path-only rebind reproduces every published count and the UNSAT conclusion |
| `l3_s1_complete_release.zip` | `49a603a487f5` | 38,515 | `cellclass:d4-l3s1-metric`, 1 cell: `(1,3) s=1 j=1 x=0`. Its two-loop catalogue `135/224/242/212/155` is also an input to the final cell | **PASS** (re-run here): 968 kernels, 609,987 kernel/layouts, 84 chain specs, 112,922 raw templates, 63,782 external records, 0 class-complement matches. Portability defect: `l3_s1_search.cpp` includes `<bits/stdc++.h>`, libstdc++-only, so `verify/compat/` supplies a shim rather than patching the release. **Scope label withdrawn**: the canonical zero is signed, the stronger all-object claim is not (`ERRATA.md` §5) |
| `l3_s2_complete_release_v2.zip` | `bcd08f010c36` | 321,086 | `cellclass:d4-l3s2`, 1 cell: `(1,3) s=2 j=1 x=0`. Its `U2` total of 30,462 is also an input to the final cell | **PASS** (re-run here): `T2_records = 1,060`, `U2_records = 30,462`. Carries a false counter: published `T2_d5 = 96` is 92 two-loop plus four one-loop `S2_d0` records; the downstream search used the 96-record superset, so its zero survives |
| `l3_s4_complete_release.zip` | `281ecff6b749` | 86,621,248 | `cellclass:d4-l3s4`, 1 cell: `(1,3) s=4 j=1 x=0`. Its `L4_d0..d3` catalogue `85,500/148,376/167,494/153,688` is also an input to the final cell | **PASS** (re-run here): 16 branches, layouts `[909, 438, 171, 45]`, five-loop kernels `76,625/1,670,256/16,861,783/104,683,172` |
| `l3_s3_final_release.zip` | `cd6123aec6c9` | 7,835,678 | `cellclass:d4-l3s3`, 1 cell: `(1,3) s=3 j=1 x=0`. **The last cell of the campaign** | **PASS** (re-run here): 15 branches, 705,944 catalogue records, 250,666,902 configurations, 2,795 side pairs, 0 residuals, `l4_d4_records = 122,372`, 1,658 original shards against 1,419 independent replay shards, 154 load-bearing. Attacked and signed by the round-2 adversarial audit |
| `superperm_all872_stage1_release.zip` | `279fca897630` | 6,244,817 | **not determined.** Carries `PROOF_J0.md`, `PROOF_L0_J0.md` and an `n = 5` artifact set from a third thread's stage 1. No cell or lemma row in the ledger depends on it, and its `j = 0` proof is the one invalidated by the `thm:872-saturated` retraction | **not run.** Staged but not replayed |

---

## Two things this table is careful about

**`superperm_all872_stage1_release.zip` has no published hash.** The other twenty were
published by their authors with a hash we then matched. For this one the value in
`SHA256SUMS.txt` is our hash of the file we received, so it binds the bytes we hold and
nothing else. There is no external value to check it against.

**The five re-run here** are `l3_s1_complete_release`, `l3_s2_complete_release_v2`,
`s1_j2_x0_complete_release_v2`, `l3_s4_complete_release` and `l3_s3_final_release`.
`src/verify_release_archives.py` extracts each staged zip, checks the outer hash, checks
every member name is traversal-safe, runs the unmodified shipped verifier and compares
every scalar it emits against the ledger. It reports member counts of 21, 59, 48, 106 and
432 respectively. Running it is what tier 3 of `verify/verify_all.py` does for these five.

## Cell coverage, counted

Twenty of the 21 archives back cells or lemmas. Counting cells without double-counting:

```
d4-l2j2-column        6 cells    s3, s4, s5, s6, s7, s8 archives
d4-l2j1-column        3 cells    l2_j1_column
d4-delta1-exactboundary 2 cells  block_packet_sharp (both), s9 (one of them, second route)
d4-l2s1j2-metric      1 cell     s1_j2_x0 and its v2 re-cut
d4-l2s2j2-column-end  1 cell     s2_j2_x0
d4-l1s1j3-metric      1 cell     s1_j3_x0
d4-l1s2j3-f1pp        1 cell     s2_beta0_h2_packet   (one branch only)
d4-l1s3j3-delta2      1 cell     delta2_l1
d4-sixhole-j1         1 cell     six_hole_j1
d4-fivehole-j1        1 cell     six_hole_j1 (embedded five-hole source)
d4-l3s1-metric        1 cell     l3_s1
d4-l3s2               1 cell     l3_s2_v2
d4-l3s4               1 cell     l3_s4
d4-l3s3               1 cell     l3_s3_final
                     ---
                      22 cells
```

That is 22 of the 115 cells at `delta = 4`. The other 93 are closed by the filters, by
capacity arithmetic over `table:M`, or by receipts held in the bulk manifest rather than in
these zips; `AUDIT.md` maps every one of them.

## The independent replay, for the record

An outside thread regenerated the large generations from source rather than re-running the
shipped verifiers, and signed **16 of the 20 cells** it examined. Its four refusals were
`(3,1) s=2 j=3` (`beta = 1` was a scratch run, since replaced), `(2,2) s=3 j=2` (frozen
state databases, source tables absent), and `(1,3) s=1` and `(1,3) s=2` (archives not then
downloaded, since obtained). Two of the four are closed. **`(2,2) s=3 j=2` is the one no
download can fix.** Its full report is `replay_1/RESIDUAL_REPLAY_REPORT.md` in the bulk
manifest.

## In-package same-day audit inventory

The release archives above are bulk artifacts. The following small adversarial
audit trees ship directly in the package so a package-only reviewer can read
the exact exchange and audit texts used by the 2026-07-28 F1/BP verdict.
Their local `SHA256SUMS` files bind every non-AppleDouble file in each tree,
and `BUNDLE_MANIFEST.json` independently binds the whole package.

| audit tree | bytes | local manifest sha256 | contents |
|---|---:|---|---|
| `audits/fable_review_20260728/` | 80,106 | `688eb1026bf3b7e51d8d277cf9ddbe59f80695af607263ab5e561c02955051ba` | Round-one verdict, all probe scripts and output, plus the audited Pro response (`9315d103...`) and premise brief (`97e96d41...`) |
| `audits/sol_verify_pro_20260728/` | 149,183 | `02e2fb2a8d522d3bf64f72570c6e499081803a55d7c55c8bb20522e669eb4cdf` | Sol-C report, independent port and proper-incidence checkers, expected JSON and run record; includes the exact canonical audit subtree, the exact canonical production source, five hash-pinned real-object fixtures, and a documented Python-3.9-compatible package execution layer |
| `audits/continuation_phase_fibres_20260728/` | 4,077,129 | `99f588fed384ed5244278b04725cd90e49dfd08baa2806926741da7ce21b432f` | Risk D component-kernel, residual-forest, and case/layout fibre audits over all 2,110 phase-divergent packed fibres, with source-bound receipts, projection, frozen producer sources, and the exact seed archive |

The package execution layer does not rewrite the canonical audit evidence:
`audits/sol_verify_pro_20260728/canonical/SHA256SUMS` is itself
`3f27e23a943f35c35a51c471d95cf3c81fe8600e111284153b2d2aadbfc63860`
and verifies the original campaign bytes.
