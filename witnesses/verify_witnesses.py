"""Confirm every witness in this directory, from nothing but the standard library.

    python3 witnesses/verify_witnesses.py

Runs in a couple of seconds on stock Python 3.9. It imports nothing from `src/`
and nothing from PyPI, on purpose: the upper bound `a(6) <= 872` is the one part
of this package a reader should not have to take on trust from our own machinery.
If you distrust everything else here, this file is still checkable by reading it.

WHAT IT CHECKS

  1. Each file's SHA-256 matches the value printed in `witnesses/README.md`
     (the values are repeated here so a tampered README cannot pass itself).
  2. `houston_872.txt` is a genuine superpermutation on six symbols of length
     872. That, and only that, is the upper bound. It is Robin Houston's 2014
     word: an INPUT to this proof, not a result of it.
  3. `872_nonsaturated_counterexample.txt` is also a genuine length-872
     superpermutation. Its role is negative: it refutes `thm:872-saturated`.
     See ERRATA.md §2.
  4. `n5_minimal_census.txt` holds eight genuine length-153 superpermutations on
     five symbols. Chaffin proved there are exactly eight up to relabelling, so
     this is a complete known answer to calibrate a pipeline against before
     pointing it at n = 6.

WHAT IT DOES NOT CHECK

  Nothing about the LOWER bound. No witness can establish a lower bound; that is
  what the 209 cell closures are for. This file also does not recompute the
  `(e, l, s)` structural profiles -- those need the loop model, so they live in
  `src/components.py` and are reported by `src/verify_872_saturation_refuted.py`.
  The profiles are quoted in `README.md` with their source.
"""
from __future__ import annotations

import hashlib
import pathlib
import sys
from itertools import permutations

HERE = pathlib.Path(__file__).resolve().parent

# sha256 of the FILE (word plus its trailing newline), duplicated from README.md.
EXPECT = {
    "houston_872.txt":
        "875b33ad5b2f68e451acbcf7b5e697a784ec8fd2cd39954cd64d1d6bdd6665f0",
    "872_nonsaturated_counterexample.txt":
        "ab6a6a11bd9397401c6fb882ff81ce0d3aa3375e54102080809e6deb1ede26b9",
    "n5_minimal_census.txt":
        "fcaf54929d1ccc39b3c27f1646c3c511d0b59dc2d12d3beda1511bcb9007152a",
}

# sha256 of the WORD ALONE, no newline. This is the form the campaign's corpus
# scan uses, and the form `src/verify_872_saturation_refuted.py` looks for.
WORD_SHA = {
    "houston_872.txt":
        "05c6ee7c7a0075fff25a15a7a4ffd47f86cf7da9868dd53dff69ef7ed99a701b",
    "872_nonsaturated_counterexample.txt":
        "0beb1c3e927e6c7bb12844496c126928e4d0bb34109f3bf507fd0ccfe9fb20af",
}

FAIL: list = []


def check(cond, msg):
    print(f"  [{'ok  ' if cond else 'FAIL'}] {msg}")
    if not cond:
        FAIL.append(msg)


def is_superpermutation(s: str, n: int):
    """True iff every one of the n! permutations of '1'..'n' occurs in `s`.

    Deliberately the dumbest possible implementation: slide a width-n window,
    keep the windows that are permutations, compare the set with the full set.
    """
    alphabet = {chr(ord("1") + k) for k in range(n)}
    foreign = sorted(set(s) - alphabet)
    found = set()
    for i in range(len(s) - n + 1):
        w = s[i:i + n]
        if len(set(w)) == n and set(w) <= alphabet:
            found.add(w)
    target = {"".join(p) for p in permutations(sorted(alphabet))}
    missing = sorted(target - found)
    return (not foreign and not missing), len(found), len(target), foreign, missing


def main() -> int:
    print("File hashes")
    text = {}
    for name, want in EXPECT.items():
        p = HERE / name
        if not p.exists():
            check(False, f"{name} is missing")
            continue
        raw = p.read_bytes()
        check(hashlib.sha256(raw).hexdigest() == want,
              f"{name}  sha256 {want[:16]}...  ({len(raw):,} bytes)")
        text[name] = raw.decode()

    print("\nThe upper bound: Houston's length-872 word (2014, not our work)")
    w = text.get("houston_872.txt", "").strip()
    check(len(w) == 872, f"length is {len(w)}")
    ok, found, need, foreign, missing = is_superpermutation(w, 6)
    check(ok, f"all {need} permutations of 123456 occur as substrings "
              f"(found {found}, foreign symbols {foreign}, "
              f"first missing {missing[0] if missing else None})")
    check(hashlib.sha256(w.encode()).hexdigest() == WORD_SHA["houston_872.txt"],
          "word-only sha256 matches the corpus form")
    if ok and len(w) == 872:
        print("        ==> a(6) <= 872.")

    print("\nThe counterexample that refuted thm:872-saturated (ERRATA.md 2)")
    w = text.get("872_nonsaturated_counterexample.txt", "").strip()
    check(len(w) == 872, f"length is {len(w)}")
    ok, found, need, foreign, missing = is_superpermutation(w, 6)
    check(ok, f"it too is a genuine superpermutation ({found}/{need} windows)")
    check(hashlib.sha256(w.encode()).hexdigest()
          == WORD_SHA["872_nonsaturated_counterexample.txt"],
          "word-only sha256 is the 0beb1c3e... the ledger and ERRATA.md name")

    print("\nThe n = 5 calibration gate: all eight minimal 153s")
    lines = [ln for ln in text.get("n5_minimal_census.txt", "").splitlines() if ln.strip()]
    check(len(lines) == 8, f"{len(lines)} witnesses (Chaffin: exactly 8 up to relabelling)")
    bad = 0
    for ln in lines:
        word = ln.split(":", 1)[1].strip() if ":" in ln else ln.strip()
        ok, found, need, _, _ = is_superpermutation(word, 5)
        if not (ok and len(word) == 153):
            bad += 1
    check(bad == 0, f"every one is a genuine length-153 superpermutation on 5 symbols")

    print()
    if FAIL:
        print(f"FAILED {len(FAIL)}:")
        for f in FAIL:
            print("   -", f)
        return 1
    print("All witnesses verify.")
    print("Remember what this establishes: the UPPER bound only. The lower bound")
    print("is the 209 cell closures, and no witness can carry it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
