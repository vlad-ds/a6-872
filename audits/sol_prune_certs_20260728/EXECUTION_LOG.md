# Receipt execution log

Date: 2026-07-28  
Host scope: local campaign snapshot; no ledger or production source edits

## Executed in this audit

| Receipt | Command contract | Result |
|---|---|---|
| R0/R1 completeness negative control | stock `/usr/bin/python3 receipts/check_r0r1_complete_type_confusion.py` byte-compared to `r0r1_complete_type_confusion.expected.json` | PASS, exit 0; malformed string `"false"` authorizes `UNSAT` as expected by the negative control |
| S5/S6 outer-empty universe | stock `/usr/bin/python3 receipts/check_outer_empty_layouts.py` byte-compared to `outer_empty_layouts.expected.json` | PASS, exit 0; 896 S5 and 352 S6 case rows omitted |
| s1/j3 finite prune universes | stock `/usr/bin/python3 receipts/check_s1_j3_prune_universes.py --check` | PASS, exit 0 |
| l2/j1 empty-tail universe | stock `/usr/bin/python3 receipts/check_l2j1_empty_tail.py --output <temp>` byte-compared to `l2j1_empty_tail.expected.json` | PASS, exit 0; 230 kernels, 16,560 live-order configurations, zero preterminal carriers |
| low-s l3 Risk-D invariants | stock `/usr/bin/python3 receipts/check_risk_d_l3_low_invariants.py` byte-compared to `risk_d_l3_low_invariants.expected.json` | PASS, exit 0; 462 independent resource cases, exact ordered-layout censuses, 40 catalogue schema scans, and eight s3/s4 byte-equality checks |
| completed audit-bundle structure | stock `/usr/bin/python3 receipts/check_audit_bundle.py --check` | PASS, exit 0; 208 one-to-one certificate links, 15 Risk-D owners, 44 index-child links, zero missing paths, zero AppleDouble files |
| final audit-directory seal | sorted non-AppleDouble `shasum -a 256` manifest followed by `shasum -a 256 -c SHA256SUMS` | PASS, exit 0; 839 files bound |
| bounded general-kernel conformance | stock `/usr/bin/python3 -B audits/kernel_generator_conformance_20260728/check_receipt.py` | PASS; 10,219,660 assignments, 423 strata, symmetric difference 0, broken-rule negative control misses 3,456 |
| symbol/relabel equivariance | stock `/usr/bin/python3 audits/sol_gaps_task_b_20260728/task_b_equivariance_audit.py` byte-compared to its existing receipt | PASS, exit 0 |

## Read-only blast-radius checks

- Every staged
  `pro/r0r1/superperm_certificate_pipeline/runs_r0/r0_generated/e1_l3_s{5,6,7,8,9}_j1.meta.json`
  encodes `complete` with JSON type `boolean` and value `true`.
- Campaign and proof-package `check_pro_reset_ports.py` copies had identical
  SHA-256
  `737b619017e3c4e78fc53439ad990abf63b012708329942c3a87baf2ca817f11`
  at the Task-1 snapshot.
- The S3/S4/S5/S6 frozen archive SHA-256 values recorded in their failed
  certificates match the staged files.

## Existing independent receipts consumed by proof

These were read and hash-bound but not regenerated as new files here:

- `replay_1/evidence/l2_j1/comparison.json`, SHA-256
  `44ec7ea2139f9ff1a7ebb3922e2f43b651852084a94f1e8c186f14ea1f71084a`;
- `audits/sol_gaps_task_b_20260728/task_b_equivariance_receipt.json`;
- `audits/kernel_generator_conformance_20260728/receipt.json`, SHA-256
  `c1db01737887ec08860f4743ee546dcc0175ff80cea54197ef9cf7cb5ccb90fd`;
- S3 empty-aware and S4 positional recut receipts named in the failed
  certificates.

Production zero logs or author verifiers are not relabelled as independent
receipts merely because they execute successfully.

## Packaging hygiene

Removed 327 macOS AppleDouble `._*` resource-fork files from this owned audit
directory before generating the final manifest. No certificate, receipt,
production source, ledger, or package artifact was removed.
