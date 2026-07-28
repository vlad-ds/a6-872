# Task 1 — Sol-A round-2 conformance cross-check

**Status:** PENDING — no Sol-A round-2 report was relayed with this brief or
found in the campaign audit tree as of 2026-07-28.

The task is explicitly conditional on receipt of Sol-A's report. No
pass/fail conformance verdict is issued against an in-progress filesystem
snapshot.

## Snapshot observation, not a verdict

At the audit read:

- the proof-package ledger contained the three proposed split rows;
- the campaign ledger did not yet contain those three rows;
- both ledgers retained `gap:port-theorem-sketch` at `sketch` with the
  non-consumption text;
- the package still retained the superseded historical
  `lemma:pro-reset-l4-premise`;
- the campaign and package copies of `check_pro_reset_ports.py` had matching
  SHA-256
  `737b619017e3c4e78fc53439ad990abf63b012708329942c3a87baf2ca817f11`;
- the campaign `MATH.md` displayed
  `eta_rev=sum_H(r_H-1)=X-kappa+1`;
- no ledger registration labelled Claim 8 was found.

These facts are compatible with work in progress and must be refreshed after
the report identifies the claimed final state.

## Required report-time checklist

| Item | Required conformance test | Status now |
|---|---|---|
| Four mathematical rows | Exact statements, scopes, tiers, and historical-row retention; canonical scope must occur in the `oneblock-full-q-run-wall` statement itself | PENDING |
| Open G1 row | `gap:port-theorem-sketch` stays `sketch` and explicitly says F1/pro-reset, BP, F2 one-block, and repaired consumers do not consume G1 | PENDING final-state readback |
| Dependency edits | Check every edge in §10.2, including the hidden `lemma:block-packet` edge on `cellclass:d4-l1s3j3-delta2` | PENDING |
| `eta_rev` | `sum_H(r_H-1)=X-kappa+1`, with `J_int=sum_H(t_H-r_H)` separate and Appendix A.2 weights synchronized | PENDING final-state readback |
| Checker synchronization | Campaign/package P4 scripts and expected artifacts agree and execute fail-closed | PENDING execution against final report |
| Claim 8 | Must not be registered as proved; only the corrected prune schema may be registered | PENDING final-state readback |
| Improvisation audit | Compare every mutation claimed in the report with §10 and flag any unspecified addition or scope change | PENDING report |

When the report arrives, refresh both the campaign and proof-package ledgers,
run their validators/checkers, compare artifact hashes, and replace this
conditional status with a short per-item verdict.
