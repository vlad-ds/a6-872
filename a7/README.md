# a(7) >= 5896, conditionally

The companion result described in Section 10.3 of the proof paper: running the same framework at
`n = 7` yields `a(7) >= 5896` against the published lower bound 5884 and the best known
construction 5906.

**Status: theorem candidate.** The result is conditional on the theorem layer of the `a(6)`
paper and inherits its certification grade. It has passed an independent adversarial audit
(`ADVERSARIAL_AUDIT.md`) and, after a correction-only revision, a follow-up spot-check
(`SPOTCHECK_MEMO.md`): computation confirmed; conditional implication confirmed; all ten audit
corrections verified applied with no mathematical content moved (lower-level margins
independently reconfirmed at 27/16/5; the pinned replay reproduces all outputs byte-identically).
Referee grade is withheld pending an independent rerun on separate hardware, plus two disclosed
hygiene residuals in this bundle: `replay_all.sh` canonicalizes a path before its symlink check,
so a **user-created** internal symlink inside a permitted work directory could have its target
deleted (the shipped bundle contains no symlinks — verified — so pristine replays are
unaffected); and eight scripts changed mode `0644 -> 0755` without a changelog entry.

- `bundle_v2/` — the correction-only replay bundle: enumerators, verifiers, seam checkers, logs,
  the delta-12 frontier, `SHA256SUMS.txt` (35 payload files), and `CHANGELOG.md` mapping every
  correction to the audit that required it.
- `ADVERSARIAL_AUDIT.md` — the full adversarial audit of the original claim, whose ten-item
  correction list bundle v2 implements.

Replay: see `bundle_v2/README.md`. Pinned interpreter CPython 3.12.12; the verifiers reject
optimized execution.
