# Witnesses

**Everything in this directory establishes the UPPER bound, and nothing else.**

`a(6) <= 872` is a witness: exhibit a string, count its symbols, check that all 720 permutations
occur. That is the whole argument, it takes seconds, and it does not depend on a single line of
the rest of this package.

**`a(6) >= 872` is not a witness and cannot be one.** No string can testify that no shorter string
exists. The lower bound is the 209 cell closures; see `CLAIM.md` and `AUDIT.md`. Nothing in this
directory bears on it.

## Verifying

```bash
python3 witnesses/verify_witnesses.py
```

A couple of seconds on stock Python 3.9. It imports nothing from `src/` and nothing from PyPI,
deliberately: the upper bound is the one part of this package a reader should not have to take on
trust from our own machinery. Its superpermutation test is the dumbest possible implementation, a
sliding width-6 window compared against the full permutation set. It checks each file's SHA-256
against the values below, which are duplicated inside the script so that a tampered README cannot
pass itself.

Every word in this directory was additionally recomputed clean-room (28 July 2026): an isolated
implementer, given only the published definitions with no expected values, reproduced each word's
full coordinate profile exactly (`AUDIT_REPORT.md` §6.5).

---

## `houston_872.txt`

**The upper bound. Not our work.**

Robin Houston's 872-symbol superpermutation on six symbols, 2014, found by encoding the problem as
an asymmetric travelling-salesman instance and running the LKH heuristic solver (arXiv:1408.5108).
It falsified the Ashlock–Tillotson conjecture at `n = 6`.

```
file sha256   875b33ad5b2f68e451acbcf7b5e697a784ec8fd2cd39954cd64d1d6bdd6665f0   (873 bytes)
word sha256   05c6ee7c7a0075fff25a15a7a4ffd47f86cf7da9868dd53dff69ef7ed99a701b   (872 symbols)
```

Two hashes because there are two conventions: the **file** hash covers the word plus trailing
newline; the **word** hash covers the 872 symbols alone and is the form the corpus scan uses (also
the hash of `data/houston_872_raw.txt`, the newline-free copy the shipped checkers read).

Houston's word is also the severe test of the theory, not merely an input to the bound. It has
`s = 25` and a single 125-arc block spanning 25 loops, sitting at `B = v - s = 4` exactly — the
confinement theorem at equality (`math/MATH.md` §8.22.3) — and it sits at equality on **both**
unconditional filters: `F1` reads `Delta + delta = 0 + 5 = 5` and `F2` reads `20 = 20`. The known
minima are extremal for this theory in the strongest sense.

## `872_nonsaturated_counterexample.txt`

**A refutation of one of our own claims.** Its role here is negative.

`thm:872-saturated` asserted that every length-872 superpermutation is saturated, with `Delta = 0`
and `kappa = 4(e+1)`. This word is a genuine length-872 superpermutation, 720 of 720 windows, with

```
(e, l, s) = (0, 5, 23),   Delta = 2,   beta = 0,   kappa = 6,   waste 147
```

so `Delta` is not 0 and `kappa = 6 > 4`. The failure is systematic rather than a one-off: of
22,062 symmetry-distinct classes in the corpus, 512 are not saturated, and those 512 are exactly
the 512 numerical failures of `kappa <= 4(e+1)`. The correct instrument is the generalized reset
bound `kappa <= 5h + 4(eta+1)`, which has zero failures on the same corpus. The full account,
including the fact that the theorem's own checker passed while the theorem was false, is
`ERRATA.md`.

```
file sha256   ab6a6a11bd9397401c6fb882ff81ce0d3aa3375e54102080809e6deb1ede26b9   (873 bytes)
word sha256   0beb1c3e927e6c7bb12844496c126928e4d0bb34109f3bf507fd0ccfe9fb20af   (872 symbols)
```

Provenance: line 192 of `data/witnesses_872/e0_l5.txt` in the campaign repository; the word also
appears in `data/872-nonstandard.txt`. `verify_witnesses.py` confirms the word and hash; the
coordinate profile needs the loop model and is recomputed by `src/verify_872_saturation_refuted.py`
against the corpus from the data bundle.

## `n5_minimal_census.txt`

**A calibration gate, not evidence about `n = 6`.**

All eight minimal superpermutations on five symbols, each of length 153. Chaffin proved there are
exactly eight up to relabelling, so this is a complete known answer: a pipeline that cannot
reproduce it should not be pointed at `n = 6`.

```
file sha256   fcaf54929d1ccc39b3c27f1646c3c511d0b59dc2d12d3beda1511bcb9007152a   (1,424 bytes)
```

Byte-identical to `data/n5_minimal_census.txt`, which several shipped checkers read directly.

Each line is labelled with the witness's structural profile: `(e = 1, v = 6, s = 0)` for two and
`(e = 0, v = 7, s = 4)` for the other six. **All eight are saturated** (`Delta = (n-1)l - s = 0`):
the six with `l = 1` saturate the split tax non-trivially at `s = 4 = 4l`, the two with `l = 0`
trivially. The six non-trivial ones are what make this file a gate: any argument that "cleanly
eliminates" early exits proves the false statement `a(5) >= 154`, and this file is how you find
that out cheaply, before spending anything on `n = 6`.

## `verify_witnesses.py`

```
sha256   214a053b5cd1cf5484e408d0b7808e583b813a99595be6c6e5ada4f9b4c1282a
```

Standard library only. Exits nonzero and names every failure.

---

## What this directory does not contain

- **No 871.** There is none; that is the theorem.
- **No lower-bound certificate.** Those are in `archives/`, `ledger/` and the bulk manifest.
- **Not the full 872 corpus.** The census used to refute `thm:872-saturated` is not in git; its
  five files and the `witnesses_872` directory are hash-listed in `archives/BULK_MANIFEST.json`,
  so `verify/fetch_archives.py` retrieves them and the tier-3 check that reads them
  (`src/verify_872_saturation_refuted.py`) runs from a fresh clone after the fetch. The single
  word that carries the refutation is here, in full, and needs none of them.
- **Not the 873.** The campaign's own length-873 superpermutation lives in
  `data/superperm_n6_873.txt`, because checkers read it. It witnesses a weaker upper bound and is
  used as a calibration object: its profile is `(e, l, s) = (6, 0, 0)` with
  `Delta = beta = j = 0`, `B = 24`, `x = 6` — all six of its excess units are boundary-weight
  excess. It satisfies both filters with slack (`F1` at 6 against 5, `F2` at 24 against 20);
  the equality case of both filters belongs to Houston's word, above.
