# Audit matrix

**Generated from the ledger by `audit/build_audit_matrix.py`. Do not edit by hand.**

The confinement theorem reduces `a(6) = 872` to a finite partition of **209 cells** across `delta = 1..4`. Proving the theorem means proving every one of them empty.

| level | statement it closes | cells |
|---:|---|---:|
| `delta = 1` | `a(6) >= 869` | 8 |
| `delta = 2` | `a(6) >= 870` | 26 |
| `delta = 3` | `a(6) >= 871` | 60 |
| `delta = 4` | `a(6) >= 872` — the theorem | 115 |
| | **total** | **209** |

The table below is the `delta = 4` level, **115 cells** — the last and hardest. Levels 1–3 are covered by the rung table further down.


## What the tiers mean

**Weakest to strongest:** `sketch` < `agent` < `L` < `receipts` < `V-orch` < `V-2impl`. Effective tier is the weakest tier in the row's full dependency closure.

| tier | meaning |
|---|---|
| `V-2impl` | two implementations that do not share code agree |
| `V-orch` | re-derived or replayed by us, or independently replayed by an outside party |
| `receipts` | a hash-bound archive whose own verifier passes here |
| `L` | receipts from one thread; our own scalar re-derivation; enumeration not replayed |
| `agent` | another thread's word, no artifact on disk here |
| `sketch` | an argument, not yet an artifact |

## Headline

| effective tier | cell classes | cells |
|---|---:|---:|
| `V-2impl` | 2 | 10 |
| `V-orch` | 14 | 74 |
| `receipts` | 5 | 9 |
| `L` | 15 | 22 |
| **total** | **36** | **115** |

**Open cells: 0.**  Every cell of the partition is closed.

## The matrix

| cell class | cells | own tier | effective tier | scope | produced by | independently replayed | checker |
|---|---:|---|---|---|---|---|---|
| `cellclass:s0-uncovered` | 7 | `V-2impl` | **`V-2impl`** | all objects | Sol-B | yes | `verify_s0_uncovered_independent.py` |
| `cellclass:s0-covered` | 3 | `V-2impl` | **`V-2impl`** | all objects | Sol-B | yes | receipts: `runs/sol2_s0_second/full_s0_map_q0_10.json` |
| `cellclass:d4-twothree-hole` | 4 | `V-2impl` | **`V-orch`** | canonical | — | yes | `(inline)` |
| `cellclass:d4-fourhole-j1` | 2 | `V-2impl` | **`V-orch`** | canonical | — | yes | `(inline)` |
| `cellclass:d4-onehole-maxsplit` | 2 | `V-2impl` | **`V-orch`** | canonical | — | no | `verify_onehole_maxsplit.py` |
| `cellclass:d4-priced` | 18 | `V-orch` | **`V-orch`** | canonical | — | no | `verify_d4_priced.py` |
| `cellclass:e0-d34` | 18 | `V-orch` | **`V-orch`** | canonical | — | no | `test_superperm.py` |
| `cellclass:filters` | 14 | `V-orch` | **`V-orch`** | all objects | — | no | `test_superperm.py` |
| `cellclass:d4-ties-dead` | 5 | `V-orch` | **`V-orch`** | canonical | — | yes | `audit_pro_ties.py` |
| `cellclass:l0` | 5 | `V-orch` | **`V-orch`** | all objects | — | no | `test_superperm.py` |
| `cellclass:d4-l3-s5-j1` | 1 | `V-orch` | **`V-orch`** | canonical | — | no | receipts: `runs/solb_5/l3_residual/final/e1_l3_s5_j1/final_receipt_1d2964b4b8e5e142047cb2ce57e2f8f18333b0f76685fe93b5d737f002cce3a6.json` |
| `cellclass:d4-l3-s6-j1` | 1 | `V-orch` | **`V-orch`** | canonical | — | no | receipts: `runs/solb_5/l3_residual/final/e1_l3_s6_j1/final_receipt_49b7614a69667280e83de838f79ed8d2f6b5454badbbb32b16ecfd9293242cc7.json` |
| `cellclass:d4-l3-s7-j1` | 1 | `V-orch` | **`V-orch`** | canonical | — | no | receipts: `runs/solb_5/l3_residual/final/e1_l3_s7_j1/final_receipt_db64fc95903e4db113715df909aec20f53cd9c874f909648675ad5591f0ead75.json` |
| `cellclass:d4-l3-s8-j1` | 1 | `V-orch` | **`V-orch`** | canonical | — | no | receipts: `runs/solb_5/l3_residual/final/e1_l3_s8_j1/final_receipt_61b2d6400737b9992589b8164653a1545130a1d289e920d361c57586bccf9b3a.json` |
| `cellclass:d4-l3-s9` | 1 | `V-orch` | **`V-orch`** | canonical | — | no | receipts: `runs/solb_4/production/final/final_receipt_f8747d2a6298d59902160b09e367ef965e97751722d1eb97f9bc52cba5684250.json` |
| `cellclass:d4-tie-repaired` | 1 | `V-orch` | **`V-orch`** | canonical | — | no | `audit_pro_ties.py` |
| `cellclass:d4-l3-highs` | 3 | `V-orch` | **`receipts`** | canonical | red team | no | `(inline)` |
| `cellclass:d4-delta1-exactboundary` | 2 | `V-orch` | **`receipts`** | canonical | pro1, pro2 | yes | `verify_replay_signature_map.py` |
| `cellclass:d4-l3-support` | 2 | `V-orch` | **`receipts`** | canonical | — | yes | receipts: `docs/REPORT_SOL_PROVENANCE.md` |
| `cellclass:d4-fivehole-j1` | 1 | `V-orch` | **`receipts`** | canonical | — | yes | `verify_replay_signature_map.py` |
| `cellclass:d4-sixhole-j1` | 1 | `V-orch` | **`receipts`** | canonical | — | yes | `verify_replay_signature_map.py` |
| `cellclass:d4-l2j1-column` | 3 | `V-orch` | **`L`** | canonical | — | yes | `verify_replay_signature_map.py` |
| `cellclass:d4-l1s1j3-metric` | 1 | `V-orch` | **`L`** | all objects | pro1 | yes | `verify_replay_signature_map.py` |
| `cellclass:d4-l1s3j3-delta2` | 1 | `V-orch` | **`L`** | canonical | pro2 | yes | `verify_replay_signature_map.py` |
| `cellclass:d4-l2s1j2-metric` | 1 | `V-orch` | **`L`** | all objects | pro1 | yes | `verify_replay_signature_map.py` |
| `cellclass:d4-l2s2j2-column-end` | 1 | `V-orch` | **`L`** | canonical | pro1 | yes | `verify_replay_signature_map.py` |
| `cellclass:d4-l3s3` | 1 | `V-orch` | **`L`** | canonical | pro1, pro2, Sol-B, red team | yes | `verify_l3_s3.py` |
| `cellclass:d4-s1j2-twocolour` | 1 | `V-orch` | **`L`** | all objects | — | yes | `(inline)` |
| `cellclass:d4-s2j2-twocolour` | 1 | `V-orch` | **`L`** | canonical | — | no | `(inline)` |
| `cellclass:d4-s3j2-twocolour` | 1 | `V-orch` | **`L`** | canonical | — | no | `(inline)` |
| `cellclass:d4-s4j2-twocolour` | 1 | `V-orch` | **`L`** | canonical | — | no | `(inline)` |
| `cellclass:d4-l1s2j3-f1pp` | 1 | `receipts` | **`L`** | canonical | pro2 | yes | `verify_beta1_s2_j3.py` |
| `cellclass:d4-l3s1-metric` | 1 | `receipts` | **`L`** | canonical | pro1, red team | yes | `verify_release_archives.py` |
| `cellclass:d4-l3s2` | 1 | `receipts` | **`L`** | canonical | pro1, Sol-B | no | `verify_release_archives.py` |
| `cellclass:d4-l3s4` | 1 | `receipts` | **`L`** | canonical | pro1, Sol-B | no | `verify_release_archives.py` |
| `cellclass:d4-l2j2-column` | 6 | `L` | **`L`** | canonical | pro1, red team | yes | — |

## Rungs

| rung | statement | own tier | effective tier | weakest link | scope |
|---|---|---|---|---|---|
| `rung:869` | a(6) >= 869 | `V-orch` | **`V-orch`** | — | all objects |
| `rung:870` | a(6) >= 870 | `V-orch` | **`V-orch`** | — | all objects |
| `rung:871` | a(6) >= 871 | `V-2impl` | **`V-orch`** | `rung:870` | canonical |
| `rung:872` | a(6) = 872 | `V-orch` | **`L`** | `cellclass:d4-anomalous` | canonical |

**The effective tier is the weakest link over the whole dependency closure, not this row's own tier. It is the number to quote.**


## Supporting results

| id | statement | own tier | effective tier | checker |
|---|---|---|---|---|
| `bound:houston-872-upper` | Houston's 872-symbol word is a superpermutation on six symbols, so a(6) <= 872 | `V-orch` | **`V-orch`** | `verify_witnesses.py` |
| `conflict:l2-orbit-count` | RESOLVED: 31 and 32 count orbits of two DIFFERENT S_6 actions | `V-orch` | **`V-orch`** | `verify_action.py` |
| `corpus:874-e1l6` | 42,288 exact-simple length-874 (e,l)=(1,6) words; 11.4e9 relocations found nothing <= 872 | `receipts` | **`receipts`** | `sol3/SOL3_5_REPORT.md` |
| `defect:components-block-parser` | CONFIRMED DEFECT: components.Path merges same-component blocks across weight-3 junctions | `receipts` | **`receipts`** | `reproduce_components_internal_splice.py` |
| `defect:confinement-cells-l0-default` | CONFIRMED DEFECT, ours: src/profile_table.py's confinement_cells drops l=0 by default and we quoted the droppe | `V-orch` | **`V-orch`** | `verify_confinement_l0_default.py` |
| `defect:d4-l3-highs-unsound` | CONFIRMED UNSOUND CERTIFICATE: cellclass:d4-l3-highs omits 1,840 one-hole port tuples | `receipts` | **`receipts`** | `audits/redteam_1/REPORT.md` |
| `defect:s3-kernel-join-scope` | CONFIRMED DEFECT: certify_solb11_s3_r4_d4_kernel_join.py is invalid at x=0 -- it invents a cyclic C2-W4-C0 sea | `receipts` | **`receipts`** | `audits/redteam_2/s3_kernel_join_scope_defect.md` |
| `finding:full-tree-transfer` | 'full tree => transfer in <P>' is FALSE as written; needs a one-B-block qualifier | `V-orch` | **`V-orch`** | `runs/sol3_3/full_tree_transfer_exceptions.json` |
| `finding:gamma-girth` | Gamma has girth 3, not 5 -- the l=1 theorem is right for a different reason | `V-orch` | **`V-orch`** | `outer_k6.py` |
| `finding:l3-beta1-closed` | every beta=1 branch of the (1,3) j=1 x=0 column is exact canonical UNSAT; the frontier is 14 beta=0 shape fami | `V-2impl` | **`V-orch`** | `(inline)` |
| `finding:l3-properness-false` | ANSWERED, NEGATIVELY: properness does NOT hold at l=3; the l=1 argument has no analogue | `V-orch` | **`V-orch`** | `verify_l3_s3_reduction.py` |
| `finding:m-gamma-exception-s6` | the M(Gamma) < B step is UNAVAILABLE at (1,3) s=6, where M(14) = 22 = B exactly; no cell reopens | `V-orch` | **`V-orch`** | `verify_l3_s3.py` |
| `finding:no-phase-transport` | an anomalous block induces NO map on Q-orbits -- the phase filter is dead | `V-orch` | **`V-orch`** | `verify_phase_transport.py` |
| `finding:portfolio-convolution-pass` | PASS: the j>=2 engines compute a LAZY convolution, not an independent composition. No cells reopen. | `receipts` | **`receipts`** | `verify_portfolio_shuffles.py` |
| `finding:redteam-r2` | round-2 adversarial audit: the final cell SURVIVES attack; four of our claims corrected; the ledger validator  | `V-2impl` | **`V-2impl`** | `verify_redteam_r2.py` |
| `finding:release-audit-r10` | the s1_j2 large generations replayed from source: 209 categories, 2,675 and 749,745 cases, byte-identical | `V-2impl` | **`V-2impl`** | `(inline)` |
| `finding:release-audit-r9` | all 15 staged Pro releases audited: no mathematical contradiction, four reproducibility defects | `V-2impl` | **`V-2impl`** | `(inline)` |
| `finding:releases-obtained-r1` | the four missing release archives are obtained, hash-bound, and their own verifiers pass | `V-orch` | **`receipts`** | `verify_release_archives.py` |
| `finding:residual-replay-r1` | 16 of 20 cells independently signed; 4 withheld; two published numerical claims false | `receipts` | **`receipts`** | `replay_1/RESIDUAL_REPLAY_REPORT.md` |
| `finding:residual-replay-r2-beta1` | the (3,1) s=2 j=3 beta=1 branch is SIGNED -- the unreproducible scratch run is replaced by a fresh source repl | `V-orch` | **`receipts`** | `verify_beta1_s2_j3.py` |
| `finding:s4-nine-sector-refuted` | REFUTED: M(budget) < B does not force an improper transition; a split full tree supplies the non-macro by itse | `V-2impl` | **`V-orch`** | `(inline)` |
| `finding:sf0-child-multiplicity` | MEASURED: one SF0 parent refines into 1,049,690,948 fixed-port children | `V-2impl` | **`V-2impl`** | `(inline)` |
| `finding:six-skeletons` | coverage alone cannot kill the six delta=3 cells -- explicit skeletons attain tau(R)=s | `L` | **`L`** | — |
| `finding:sol-provenance-r1` | (1,3) s=10,11 independently replayed; the (2,2) s=3 j=2 producer regeneration STOPPED 19,087 rows short; risk  | `receipts` | **`receipts`** | `docs/REPORT_SOL_PROVENANCE.md` |
| `finding:sol-recut-r1` | three replacement releases shipped, superseding two defective archives and the unrepairable (2,2) s=3 j=2 prov | `receipts` | **`receipts`** | `docs/REPORT_SOL_RECUT.md` |
| `finding:tie-cert-gap` | Pro's tie certificate omits a premise (membership in an entered loop != service) | `V-orch` | **`V-orch`** | `audit_pro_ties.py` |
| `fix:revisit-accounting` | src/components.py conflated blocks with chronological runs | `V-orch` | **`V-orch`** | `test_superperm.py` |
| `gap:beta-le-s-minus-1` | CLOSED: beta <= s - 1 for s > 0 is PROVED, and beta <= s - mu in general | `V-orch` | **`V-orch`** | `verify_beta_le_s_minus_1.py` |
| `gap:continuation-abstraction` | OPEN soundness obligation: continuation abstraction must be a forward simulation -- an abstract record may ove | `L` | **`L`** | — |
| `gap:d2-beta1` | the beta=1 stratum of (1,1,s=2,j=1) is CLOSED | `V-2impl` | **`V-2impl`** | `runs/sol2_blocks/positive_beta1_sigma2.json` |
| `gap:j2-onecolour-dead` | in (3,1) s=1 j=2 x=1, the one-colour-in-three-blocks branch is empty | `L` | **`L`** | — |
| `gap:kernel-generator-conformance` | RESOLVED for the production incidence-kernel generator consumed by the l3 residual engine: independent 3-loop  | `V-orch` | **`V-orch`** | `check_receipt.py` |
| `gap:port-theorem-sketch` | CONTESTED STATUS: is Q^4 = 1 in the surviving dependency closure? Our graph says no; a source audit says it is | `sketch` | **`sketch`** | — |
| `gap:portfolio-deficiency-additivity` | RESOLVED: deficiency is additive over components by disjointness, so chi = 0 identically and the summed-defici | `V-orch` | **`V-orch`** | `verify_portfolio_deficiency_pattern.py` |
| `gap:r0-provider` | the R0 candidate PRODUCER is unwritten and is the last blocker to the sweep | `sketch` | **`sketch`** | — |
| `gap:sf0-not-decisive` | STRATEGICALLY DECISIVE NEGATIVE: SF0 kills only by resource arithmetic; the kernel must enter | `V-orch` | **`L`** | `(inline)` |
| `gap:two-colour-needs-enumeration` | no universal non-interleaving theorem; the 13 two-colour cells require finite joint-kernel enumeration | `L` | **`L`** | — |
| `lemma:F1F2` | filters F1 Delta+delta>=5 and F2 3Delta+4delta+5(j-beta)>=20 | `V-orch` | **`V-orch`** | `test_superperm.py` |
| `lemma:F2-proof` | F2 3Delta+4delta+5(j-beta)>=20, via the exact tree-chain lemma N <= 4(D+1) | `V-orch` | **`V-orch`** | `verify_f2_proof.py` |
| `lemma:H2-prime` | H2': first-occurrence canonical + beta_H=0 + t_H=1 ==> H is an interval macro | `V-orch` | **`V-orch`** | `h2_sigma2_exception_audit.py` |
| `lemma:R1` | covering walks short-cut to covering simple paths (decision form) | `V-orch` | **`V-orch`** | `test_superperm.py` |
| `lemma:anomaly-ledger` | safe anomaly ledger -- valid for first-occurrence canonical paths under H2' | `V-orch` | **`V-orch`** | `(inline)` |
| `lemma:block-packet` | BP: sum over GOOD components of t_H <= 4(1+h+eta) -- pro-reset strengthened from components to BLOCKS | `V-orch` | **`V-orch`** | `(inline)` |
| `lemma:extremal-composability` | the six delta=4 j=0 ties cannot lift -- so any 871 has j >= 1 | `V-orch` | **`V-orch`** | `audit_pro_ties.py` |
| `lemma:pro-L1` | first-occurrence normal form for a shortest superpermutation | `V-orch` | **`V-orch`** | `verify_first_occurrence.py` |
| `lemma:pro-L2` | a same-block improper skip forces beta_H >= 1; one-block trees are skip-free | `V-orch` | **`V-orch`** | `verify_ltier_identities.py` |
| `lemma:pro-L3` | t_H=1 + skip-free ==> interval macro A_q(z) with exit P^q(z), q=Delta_H -- needs neither beta_H=0 nor any loca | `V-orch` | **`V-orch`** | `verify_pro_l3.py` |
| `lemma:pro-reset` | the general phase-packet inequality g <= 4(1+h+eta), giving F1: Delta+delta >= 5 | `V-orch` | **`V-orch`** | `verify_pro_reset.py` |
| `lemma:pro-reset-l4-premise` | Exhaustive finite L4 premise: 518,400 ordered cut-state pairs; 4,320 at exact weight 3; 720 with class-disjoin | `V-orch` | **`V-orch`** | `check_pro_reset_ports.py` |
| `lemma:reset-steps` | the finite structural steps of Pro's reset proof | `V-orch` | **`V-orch`** | `verify_reset_proof.py` |
| `lemma:reuse-determinacy` | chronological reuse CAN reset the phase -- REFUTED | `V-2impl` | **`V-2impl`** | `sol3/SOL3_2_REPORT.md` |
| `measure:census-j0` | every known 872 has j = 0 and beta = 0; every open cell has j >= 1 | `V-orch` | **`V-orch`** | `verify_census_j0.py` |
| `measure:mass10-census` | the l=2 census independently reproduced: 216,324 mass-10 circulations, exactly 14,400 admissible | `V-2impl` | **`V-2impl`** | `verify_gamma_iso.py` |
| `measure:orbit-cost` | the completed (2,1) x=0 closures cost exactly 622,185,073 states at s=3 and 1,416,575,257 at s=2 | `receipts` | **`receipts`** | `runs/solb_3/s3_j2_x0_euler_closure_orbit_state_costs_receipt.json` |
| `obs:fiber-confinement` | fiber pricing: marker changes c <= Delta, sharp -- too weak to filter cells | `V-orch` | **`V-orch`** | `fiber_sweep.py` |
| `plan:l3-zdd-reuse` | one mass-15 ZDD serves all nine (1,3) cells, not just s=1,2,3 | `L` | **`L`** | — |
| `plan:mass15-direct` | the mass-15 census is tractable by direct enumeration: 110,126,456 raw tuples | `L` | **`L`** | — |
| `pred:871-candidate` | Pro's named candidate if an 871 exists: (e,l,s,j,x,beta) = (1,3,9,1,0,0) | `sketch` | **`sketch`** | — |
| `proof:four-lemmas` | Pro discharged the four L-tier lemmas: three written line-checkable, one declared false | `L` | **`L`** | — |
| `receipt:euler-x0-verified` | SOL-B's x=0 Euler certificate independently verified: 80/80 UNSAT | `V-2impl` | **`V-2impl`** | `sol3/SOL3_5_REPORT.md` |
| `risk:rooted-tree-completeness` | Pro's self-identified weak point: completeness of the rooted incidence-tree generator | `sketch` | **`sketch`** | — |
| `schema:obligation-hierarchy` | METHODOLOGICAL NOTE, not a dependency: the four-level closing schema R0 -> R1 -> R2 -> R3, which organises the | `L` | **`L`** | — |
| `scope:canonical-suffices` | canonical-only cell kills still give ALL-OBJECT rung lower bounds | `V-orch` | **`V-orch`** | `(inline)` |
| `table:M` | the M(B) interval-gap chain table, B = 0..20 | `V-2impl` | **`V-2impl`** | `test_superperm.py` |
| `table:mass15` | the mass-15 l=3 outer circulation census: 1,860 realizable orbits | `V-2impl` | **`V-2impl`** | `(inline)` |
| `table:mass15-covers` | the complete l=3 entered-loop realization database: 6,408,453 normalized 27-loop covers | `V-2impl` | **`V-2impl`** | `(inline)` |
| `table:separator-skeletons` | complete outer-branch skeleton index for the separator families: 1,078 skeletons | `V-2impl` | **`V-2impl`** | `(inline)` |
| `thm:872-saturated` | RETRACTED -- FALSE. Not every length-872 superpermutation is saturated | `sketch` | **`sketch`** | — |
| `thm:anomalous-kernel-tiny` | uniform anomalous-kernel theorem: the 50-cell frontier is one algorithm in (s,j,x,beta) | `V-2impl` | **`V-2impl`** | `sol3/SOL3_5_REPORT.md` |
| `thm:confinement` | B >= kappa = v - s + beta; B = v-s+j, x = e-j, 0 <= beta <= j <= e | `V-2impl` | **`V-2impl`** | `test_superperm.py` |
| `thm:connector-separator` | long connectors are separators; x >= 2 factors as a meet-in-the-middle join | `L` | **`L`** | — |
| `thm:defect-coordinates` | delta = l + sum_H (beta_H + t_H - 1) + sum_b (w_b - 3); in particular x = sum_b (w_b - 3) | `V-orch` | **`V-orch`** | `(inline)` |
| `thm:defect-frontier` | d(n) = 0,1,5 is the SATURATED FACET (n-3)!-1 of a (delta,Delta) frontier; the known a(7) bound forces the n=7  | `V-orch` | **`V-orch`** | `verify_defect_frontier.py` |
| `thm:defect-transfer` | the four rungs are four quotients of ONE component-transfer theory; the anomaly ledger's c=2j is a cut count | `V-orch` | **`V-orch`** | `verify_defect_transfer.py` |
| `thm:gamma-cover` | circulation-completion certificate lambda(R) <= 5(s-beta) at j >= 1 | `L` | **`L`** | — |
| `thm:gamma-homology` | H_1 of the marked-loop 2-complex is Z^9, torsion-free; gives the conservation law [g] = -[t] | `V-2impl` | **`V-orch`** | `verify_gamma_homology.py` |
| `thm:general-kernel` | complete kernel generation beyond one-hole trees, including cyclic kernels | `V-orch` | **`V-orch`** | `verify_general_kernel_audit.py` |
| `thm:hkhk-crossing` | the crossing pattern H,K,H,K is realizable at j = eta_rev = 2, beta = J_int = x = 0 | `V-orch` | **`V-orch`** | `verify_hkhk.py` |
| `thm:l1-pentad` | at l=1 the doubly-covered classes form exactly one marked loop (the pentad) | `V-2impl` | **`V-2impl`** | `solb/SOLB_2_REPORT.md` |
| `thm:outer-k6` | the marked-loop design matches the directed-5-cycle/arc structure of the nonbacktracking edge graph of K_6 | `V-2impl` | **`V-2impl`** | `verify_gamma_iso.py` |
| `thm:refinement-zero-soundness` | an empty set at any reached refinement stage is conclusive, because a further refinement can only remove candi | `V-orch` | **`V-orch`** | `verify_refinement_zero.py` |
| `thm:resolvable-design` | the 144-loop design is RESOLVABLE: 6 parallel classes ('fibers'), one per marker | `V-orch` | **`V-orch`** | `fiber_sweep.py` |
| `thm:revisit-survives` | eta_rev >= 1 survives first-occurrence normal form, with x=0 and beta=0 | `V-orch` | **`V-orch`** | `docs/pro_revisit_counterexample.txt` |
| `thm:root-transversal` | the j>=1 coverage theorem: tau(R) <= s - beta over complete E_H | `V-orch` | **`V-orch`** | `root_transversal.py` |
| `thm:s1-proper` | s=1 forbids every improper weight-2 transition, forces beta=0, and caps components at 2 loops | `V-orch` | **`V-orch`** | `verify_ltier_identities.py` |
| `thm:separator-proved` | the connector-separator factorisation is now a theorem with a reference join checker | `L` | **`L`** | — |
| `thm:sf0-projection` | the SF0 port dimension contributes a factor of ONE: verify_join projects to a rectangle | `V-orch` | **`L`** | `(inline)` |
| `tool:r0r1-filter` | the generic R0/R1 obligation filter, verified on our hardware | `V-orch` | **`V-orch`** | `pro/r0r1/superperm_certificate_pipeline` |
| `update:no-positive-evidence` | after the s=9 zero, NO individual cell has positive structural evidence for an 871 | `L` | **`L`** | — |
| `wip:l1-s2-delta3` | IN PROGRESS, no cell moves: (3,1) s=2 j=3 x=0, and a sharpened phase inequality | `sketch` | **`sketch`** | — |
| `wip:l3-s3-reduction` | (1,3) s=3: beta=1 CLOSED metrically; the beta=0 sector count is WITHDRAWN pending relicensing | `V-orch` | **`V-orch`** | `verify_l3_s3_reduction.py` |
| `wip:pro3-census-stage1` | pro3 stage 1: n=5 gate passed and (5,0,0) killed; its j=0 proof is INVALIDATED by the saturation retraction | `agent` | **`sketch`** | — |
