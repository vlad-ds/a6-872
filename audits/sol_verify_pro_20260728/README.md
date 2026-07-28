# Sol-C verification audit

This package ships the complete Sol-C audit and a package-local execution layer.

- `canonical/` is the byte-for-byte non-AppleDouble audit tree copied from
  `superperm_n6/audits/sol_verify_pro_20260728/`. Its own `SHA256SUMS` verifies
  the original report, scripts, expected JSON, and run record.
- The top-level audit files are the package-facing copies used by ledger
  checkers. `check_proper_incidence_cycles.py` differs only in replacing its
  absolute campaign source path with the adjacent `production_snapshot/`.
- Top-level `sanity_p6_objects.py` imports the package `src/` tree and reads
  Houston/873 from package `data/`. Its five additional real-object samples
  are the exact selected words in `fixtures/real_n6_objects.txt`; the checker
  pins every selected word hash.
- The production snapshot differs from the frozen campaign source only by
  spelling the non-negative integer population count as
  `bin(mask).count("1")`, which is equivalent to `mask.bit_count()` and keeps
  the package runnable on Python 3.9.
- `production_snapshot/canonical_solc_first_parent_multiplicity_audit.py` is
  the exact production source (SHA-256
  `1d7e1c857f4eb5ae9a224019e9fbd5a4cb983880ca3e2772c7f15fe6adf2102f`);
  the adjacent file used at runtime is the documented portability rewrite.

The fixture selections preserve the exact first nonempty line of campaign
`data/witnesses_872/e0_l5.txt`, `e1_l4.txt`, and `e2_l3.txt`, plus the first
two nonempty lines of `data/w872_sample49.txt`. Their upstream whole-file
SHA-256 values are respectively
`60dd21f8915e65d6a785759614055dfa39f17a0068ffe0d6290149270cf883c5`,
`62d68f8d84a667289cc4ea278af84d5d41664617d0186c1ef5661a64293753b7`,
`6974f98d0daabedc98869d4b9aee7fdcecbdb3d123695a6f4bbbaff80639699b`,
and
`9b3fe712ef44b2e8ae410c2d55343174e07e972eb5d4f58bbfdb247ab59ef4d3`.
The canonical script and its original absolute paths remain untouched under
`canonical/`.

The top-level `SHA256SUMS` binds every file in this tree except itself,
including the canonical source copy, the portability rewrite, and this note.
The bounded proper-incidence computation corroborates the universal ribbon
argument; it is not registered as a universal finite proof.
