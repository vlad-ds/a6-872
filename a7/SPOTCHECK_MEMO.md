# Spot-check memo: `a7_5896` bundle v2

Date: 2026-07-28  
Scope: targeted follow-up under `BRIEF_A7_V2_SPOTCHECK.md`, not a re-audit  
Disposition: claim remains quarantined

## Outcome

Bundle v2 preserves the conditional bound `a(7) >= 5896` and substantively
implements all ten audit corrections plus the two smaller notes. I found no
changed mathematical content, count, constant, witness, capacity, or frontier
outside the changelog.

The expected final status is almost, but not literally, reached:

| Register | Verdict |
|---|---|
| Finite computation | **CONFIRMED** |
| Mathematical implication under the inherited a(6) statements | **CONDITIONAL IMPLICATION CONFIRMED** |
| Referee-grade package | **NOT YET** |

The remaining referee-grade conditions are:

1. the inherited a(6) conditionality;
2. an independent rerun on separate physical hardware; and
3. one newly found, bounded replay-shell defect: an internal symlink alias to
   an otherwise permitted `replay_work_*` directory is accepted even though
   the script comments claim that symlinks are refused.

The third item cannot escape the bundle or delete an arbitrary external
target. It is a package-hygiene correction, not a mathematical defect. If the
guard is repaired or the no-symlink claim is explicitly weakened to the
containment policy actually enforced, only the two retained conditions in the
v2 note remain.

## Input resolution and integrity

The literal supplied path containing
`/Documents/unsolved_problems/~/Downloads/` does not exist. The bundle was
resolved at `/Users/vladgheorge/Downloads/a7_5896_bundle_v2.zip`.

Its SHA-256 is
`04ca7c91dbacee1e707da076feaf22b6749c11630888e013a4d6827ac08109da`,
exactly as stated in the brief. The archive has 37 members including its root
directory, no unsafe names or symlinks, and no CRC failure. All 35 payloads in
`SHA256SUMS.txt` pass; the manifest itself is the sole unlisted file.

Exact input identities are in `INPUT_RECEIPT.json`.

## 1. Diff discipline

**PASS at the substantive level.**

The release inventory changes from 30 v1 payloads to 35 v2 payloads:

- 5 added;
- 21 modified;
- 9 byte-identical;
- 0 removed.

The diff audit records 81 logical hunks. Every hunk maps to exactly one of the
ten numbered corrections or two smaller changelog notes. There are no
unexplained mathematical, content, count, or constant changes.

The key invariants are unchanged:

- `M_7(0..21) =
  5,5,9,9,13,13,16,16,20,20,24,24,27,27,31,31,34,34,36,38,40,41`;
- the complete 41-state witness, gap list, and used-class mask are identical;
- witness digest
  `36e1858f9ec7adc315496ea88b71d84ddb328cb9954a506ad91a5088ae7d6f7e`;
- 48 unique joins and 794,286 unique-job pairs, with the repeated 72-pair
  diagnostic now separated correctly;
- M21 remains 293,568 pairs and zero disjoint pairs;
- delta 11 remains `62 -> 14 -> 0`, with the four endpoint rows unchanged;
- `A7_DELTA12_FRONTIER.csv` is byte-identical, SHA-256
  `0470c95bf171c4937e327e3d85872e68a9cdcb3d0877c3a625642c16c58027bb`,
  with 332 rows and 59 beta-positive rows.

One unlisted metadata change is retained as a minor finding: eight runnable
scripts changed mode from `0644` to `0755`. This is harmless and appropriate,
but the changelog does not mention it.

Evidence: `diff/findings.md`, `diff/diff_receipt.json`, and
`diff/v2_diff_audit.py`.

## 2. New lower-level receipt

**CONFIRMED.**

The v2 implementation was compared against the prior independent audit at a
stronger granularity than its printed rows:

- exact capacity table equality;
- every `W[0..66]`;
- every `F[c][g]` for `0 <= c <= 89`, `0 <= g <= 66`;
- aggregate universe, survivor, and minimum-margin receipts;
- membership of each v2 minimizing branch in the independent minimizer set.

Results:

| Level | Branches | Survivors | Minimum margin |
|---:|---:|---:|---:|
| 8 | 2,145 | 0 | 27 |
| 9 | 3,190 | 0 | 16 |
| 10 | 4,576 | 0 | 5 |

The formerly cited level-8 branch is independently reproduced as
`kappa=128`, `W(48)=95`, margin 33.

The frozen audit directly binds the lower-level log. On a disposable copy,
mutating the level-9 branch count from 3,190 to 3,191 makes the audit exit 1
with `VerificationError: delta 8/9/10 receipt mismatch`.

Binding qualification: a standalone `audit_a7_5896.py` invocation validates
the log rather than executing the lower-level script. The documented full
replay closes the source-to-log chain by regenerating the log before running
the audit, while the manifest separately pins both script and log. This is
acceptable and was exercised successfully.

Evidence: `lower_levels/findings.md`, `spotcheck_receipt.json`, and the
comparison/negative-control logs in that directory.

## 3. Hardening retest

The substantive hardening corrections pass:

- 13 Python files parse with zero `ast.Assert` nodes;
- all 12 executable entrypoints import `proof_checks`;
- the mutated-receipt attack under `PYTHONOPTIMIZE=1` exits 1 immediately with
  a clean optimized-execution refusal, no traceback, and no false PASS;
- ordinary execution also rejects the same mutation;
- all Python entrypoints and `replay_all.sh` refuse Python 3.9.6 cleanly;
- `/`, the bundle root, arbitrary inside/outside targets, traversal, and an
  external symlink are rejected with exit 2; all containment sentinels survive.

### Bounded symlink finding

`replay_all.sh` resolves the user input with `realpath` before evaluating
`-L "$WORK"`. An internal symlink named `replay_work_internal_link` pointing
to an allowed in-bundle directory `replay_work_internal_target` therefore
becomes the target directory before `-L` is evaluated. In a disposable probe,
the guard did not reject it and the target sentinel was deleted before a
deliberately failing compiler stopped the replay.

An external symlink is still rejected because its canonical target fails the
in-bundle name policy. Thus arbitrary/external containment holds; only the
explicit no-symlink subclaim is false.

A minimal repair is to reject `-L "$WORK_CANDIDATE"` before `realpath`, then
retain the existing canonical containment check.

Evidence: `hardening/findings.md`, `hardening_receipt.json`, and focused logs.

## 4. Complete pinned replay

**CONFIRMED.**

The one-command replay completed under CPython 3.12.12 in 12.77 seconds:

```bash
PYTHON=/opt/homebrew/opt/python@3.12/libexec/bin/python3 \
  bash replay_all.sh replay_work_spotcheck
```

It rebuilt both C++ programs and completed every direct search, all `48+3`
primary joins, the independent low/G19/G20 checks, M21 continuation, the new
lower-level receipt, the delta-12 frontier, both delta-11 verifiers, the
capacity checker, the final audit, and the built-in optimized-mode negative
test.

All 15 regenerated mathematical outputs are byte-identical to their frozen,
manifest-bound counterparts. The two v1 presentation defects are fixed:

- no `sec=REPLAYe...` exponent residue;
- the frontier log names `A7_DELTA12_FRONTIER.csv`.

Evidence: `replay/full_replay.stdout.log`,
`replay/replay_comparison.json`, and `replay/optimized_rejection.stderr`.

## Final disposition

V2 clears the ten substantive correction items and preserves the conditional
5896 computation. It does **not** yet achieve the brief's literal expected end
state of only two remaining conditions because the internal-symlink refusal
subclaim is false. The eight executable-mode changes should also be recorded
in the changelog, though they are not a release blocker.

No finding weakens `a(7) >= 5896`. Keep the claim conditional and quarantined.
After the small shell guard correction and its focused retest, the only
remaining gates should be the inherited a(6) conditionality and a rerun on
separate physical hardware.
