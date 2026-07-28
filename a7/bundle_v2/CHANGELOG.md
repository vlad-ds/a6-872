# Bundle v2 correction log

This is a correction-only release. It preserves the theorem candidate
`a(7) >= 5896`, introduces no stronger bound, and maps every material change
to the adversarial-audit list.

## Ten audited corrections

1. **Lower-level receipts shipped and bound.** Added
   `verify_a7_lower_levels.py` and `verify_a7_lower_levels.log`. The script
   independently rebuilds the conservative partition-closure cap and kills the
   deliberately enlarged delta-9 and delta-10 universes by the ordinary
   master-capacity bound, with minimum margins 16 and 5. It also records the
   corrected delta-8 margin used in item 3. `audit_a7_5896.py` now requires
   these receipts, and `replay_all.sh` regenerates them.

2. **Unique seam-join count corrected.** `run_a7_mitm_tight.py`, its log, the
   proof note, the receipt checker, and the audit now distinguish 48 unique
   joins / 794,286 unique-join pairs from one repeated 72-pair diagnostic
   execution. The historical executed-pair total 794,358 is retained only as
   the explicitly labelled sum including that diagnostic.

3. **Delta-8 margins corrected in the stronger direction.** The proof note and
   new lower-level receipt state the current uniform-cap minimum kill margin
   27. The previously cited branch `(e,l,s,j,beta)=(0,8,0,0,0)` is recorded as
   `kappa=128` versus the conservative cap `W(48)=95`, margin 33. No branch is
   described as failing by one.

4. **Length-42 gap statement weakened to the proved form.** The proof note and
   verifier comments now state only the sufficient certified lower bound
   `r(42) >= 22`. The partition dynamic program uses that lower bound and does
   not claim equality for the true minimum gap at length 42.

5. **`W` terminology corrected.** `W(66)=130` is described throughout as the
   value of a conservative partition-closure cap, not as an exact large-budget
   macro capacity. Verifier output uses the same terminology.

6. **Empty-region envelope corrected.** `E(g)=max(0,W(g)-1)` is described as a
   safe upper envelope covering empty and nonempty regions, not as an equality
   attained by every region.

7. **Python requirement and deterministic pin added.** `proof_checks.py`
   requires Python 3.10+. `.python-version` pins the audited deterministic
   replay to CPython 3.12.12. `replay_all.sh` enforces that pin by default and
   permits other Python 3.10+ interpreters only under the explicit
   `ALLOW_UNPINNED_PYTHON=1` portability override.

8. **Removable assertions eliminated.** All load-bearing bare Python `assert`
   statements were replaced by explicit `require(...)` failure checks. Every
   Python entry point imports `proof_checks.py`, which rejects optimized
   execution. The full replay runs a negative test and fails unless
   `PYTHONOPTIMIZE=1` is rejected before the audit can report success.

9. **Replay shell and logs hardened.** `replay_all.sh` now guards recursive
   deletion so it can remove only `replay_work` or `replay_work_*` inside the
   bundle. Runtime normalization now consumes complete decimal or scientific
   notation, preventing remnants such as `sec=REPLAYe-06`. The delta-12 log now
   names the shipped file `A7_DELTA12_FRONTIER.csv`.

10. **Inherited conditionality and quarantine made explicit.** The proof note
    and README retain the inherited `a(6)` conditionality and say that this is
    not a referee-grade unconditional release. They request an independent
    rerun, preferably on separate hardware, before the claim leaves
    quarantine.

## Smaller audit notes folded in

- **M21 pruning described precisely.** `a7_m21_refine.py` and the proof note now
  disclose its remaining-length upper-bound cut. The cut uses only capacities
  already established through budget 20 and their conservative partition
  closure, so it is non-circular with respect to `M_7(21)=41`.
- **Capacity-refinement role corrected.** `a7_capacity_refine.py` is described
  as a checker of a hardcoded displayed table against independent receipts and
  as a witness validator, not as a standalone derivation of the table.

## Integrity changes

- Added: `CHANGELOG.md`, `.python-version`, `proof_checks.py`,
  `verify_a7_lower_levels.py`, and `verify_a7_lower_levels.log`.
- Regenerated all logs affected by source or wording corrections.
- Regenerated `SHA256SUMS.txt` over every payload file other than the manifest
  itself.
