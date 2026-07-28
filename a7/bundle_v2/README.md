# Replay bundle v2 for the conditional bound `a(7) >= 5896`

Bundle v2 applies the adversarial-audit corrections listed in `CHANGELOG.md`.
It changes no mathematical bound and adds no new theorem. The mathematical
statement, proof dependencies, and inherited conditionality are in
`A7_5896_PROOF_NOTE.md`.

## Runtime requirements

- Python **3.10 or newer**; optimized execution is forbidden.
- The canonical deterministic replay is pinned by `.python-version` to
  **CPython 3.12.12**, the independently audited interpreter.
- A C++17 compiler and a POSIX shell.

The inexpensive frozen checks work on any supported Python:

```bash
python3 audit_a7_5896.py
python3 verify_a7_lower_levels.py
python3 verify_a7_5896.py
python3 crosscheck_a7_5896.py
```

Every Python entry point imports `proof_checks.py`, which rejects Python below
3.10 and rejects `python -O`, `python -OO`, or `PYTHONOPTIMIZE` before a proof
condition is evaluated. The load-bearing checks use explicit exceptions rather
than removable `assert` statements.

## Full deterministic source replay

With CPython 3.12.12 selected, run:

```bash
bash replay_all.sh
```

`replay_all.sh` rebuilds both C++ programs, regenerates all successful logs in
a guarded `replay_work/` directory, reconstructs the delta-12 frontier, runs
the corrected delta-8/9/10 receipt and both delta-11 verifiers, runs the frozen
audit, and confirms that optimized Python execution is rejected.

For a clearly labelled portability replay on another Python 3.10+ interpreter:

```bash
ALLOW_UNPINNED_PYTHON=1 PYTHON=python3 bash replay_all.sh
```

That override is not the pinned deterministic replay. The script prints the
actual interpreter version. Its recursive deletion guard accepts only
`replay_work` or `replay_work_*` inside this bundle directory.

## Receipt map

- `a7_macro_chain.cpp` and `crosscheck_macro_chain.py`: independent direct
  base-capacity computations through budget 10.
- `a7_mitm_verify.cpp`, `run_a7_mitm_tight.py`, and independent Python seam
  checks: 48 unique joins and 794,286 unique-join mask pairs through budget 20.
  One repeated 72-pair diagnostic execution is retained and labelled
  separately.
- `a7_capacity_refine.py`: checks the frozen displayed table against the seam
  receipts and validates witnesses; it is not a standalone table derivation.
- `run_a7_m21_mitm.py` and `a7_m21_refine.py`: independent budget-21 upper and
  lower receipts. The Python continuation search uses a non-circular
  remaining-length cut derived from capacities already established through
  budget 20.
- `verify_a7_lower_levels.py`: definition-only ordinary-master receipt for
  delta 8, 9, and 10, with minimum margins 27, 16, and 5.
- `verify_a7_5896.py` and `crosscheck_a7_5896.py`: independent delta-11
  arithmetic and structural reductions.
- `A7_DELTA12_FRONTIER.csv`: the next-level frontier only; it is not used to
  strengthen the bound.

## Scope and quarantine

The new `n=7` finite work is independent of the `n=6` cell-specific kernel
catalogues and their continuation-compression obligations. The theorem
candidate still imports the abstract first-occurrence, defect/confinement,
clean-component, and master-capacity mathematics from the accompanying `n=6`
work. The `a(6)` project explicitly records its own end-to-end certification
as conditional.

Keep `a(7) >= 5896` labelled **conditional** and quarantined from a
referee-grade unconditional claim until an independent reviewer reruns this
package, preferably on separate hardware, and reviews the inherited abstract
layer.

## Integrity

`SHA256SUMS.txt` covers every payload file in the directory other than the
manifest itself. Verify it with:

```bash
sha256sum -c SHA256SUMS.txt
```
