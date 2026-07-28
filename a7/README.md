# a(7) >= 5896, conditionally

The companion result described in Section 10.3 of the proof paper: running the same framework at
`n = 7` yields `a(7) >= 5896` against the published lower bound 5884 and the best known
construction 5906.

**Status: theorem candidate, quarantined.** The result is conditional on the theorem layer of
the `a(6)` paper and inherits its certification grade. It has passed an independent adversarial
audit (`ADVERSARIAL_AUDIT.md`: computation confirmed, conditional implication confirmed,
referee-grade withheld pending an independent rerun on separate hardware).

- `bundle_v2/` — the correction-only replay bundle: enumerators, verifiers, seam checkers, logs,
  the delta-12 frontier, `SHA256SUMS.txt` (35 payload files), and `CHANGELOG.md` mapping every
  correction to the audit that required it.
- `ADVERSARIAL_AUDIT.md` — the full adversarial audit of the original claim, whose ten-item
  correction list bundle v2 implements.

Replay: see `bundle_v2/README.md`. Pinned interpreter CPython 3.12.12; the verifiers reject
optimized execution.
