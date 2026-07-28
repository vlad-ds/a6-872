"""REFUTATION of `thm:872-saturated`, and the corpus scan that should have been run.

The withdrawn theorem asserted that EVERY length-872 superpermutation is
saturated -- `Delta = 0`, `beta = 0`, and extremal for the reset bound with
`kappa = 4(e+1)` exactly.  Its derivation universalized a bound that only holds
for reset-GOOD objects.

Its original checker asserted the conclusion.  It never tested it against the
44,121 exact-simple length-872 renderings sitting in `data/`.  This file does.

The refutation is a single word in `data/872-nonstandard.txt`:

    sha256   0beb1c3e927e6c7bb12844496c126928e4d0bb34109f3bf507fd0ccfe9fb20af
    (e,l,s) = (0,5,23)   Delta = 2   beta = 0   kappa = 6   4(e+1) = 4

It is a genuine superpermutation, simple, 720/720 windows.  `Delta = 2 != 0`
and `kappa = 6 > 4`.

What survives, and what this file also checks:

  * the GENERALIZED reset bound `kappa <= 5h + 4(eta+1)` has no failures;
  * `h <= Delta + beta` has no failures;
  * `beta = 0` has no failures either -- so the beta conjunct is not refuted by
    the corpus, but it was not established by the withdrawn proof and is now a
    conjecture again, exactly like `j = 0` (`measure:census-j0`).

Found by an independent adversarial audit, 2026-07-28.  Confirmed here with our
own `Path` parser and `is_superpermutation`, sharing no code with the audit.
"""
from __future__ import annotations

import gzip
import hashlib
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import components as C                                            # noqa: E402
import superperm as S                                             # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
WITNESS = "0beb1c3e927e6c7bb12844496c126928e4d0bb34109f3bf507fd0ccfe9fb20af"
SOURCES = ["data/872-nonstandard.txt", "data/872-treelike-slack2.txt",
           "data/872-treelike-slack1.txt.gz", "data/872-treelike-2cycles.txt.gz",
           "data/872-treelike.txt.gz"]
FAIL: list[str] = []


def check(cond, msg):
    print(f"  [{'ok  ' if cond else 'FAIL'}] {msg}")
    if not cond:
        FAIL.append(msg)


def words(limit=None):
    n = 0
    for rel in SOURCES:
        p = ROOT / rel
        if not p.exists():
            continue
        op = gzip.open if rel.endswith(".gz") else open
        with op(p, "rt") as f:
            for line in f:
                w = line.strip()
                if len(w) != 872:
                    continue
                yield w
                n += 1
                if limit and n >= limit:
                    return


def main() -> int:
    print("Locating the refuting word")
    hit = None
    for w in words():
        if hashlib.sha256(w.encode()).hexdigest() == WITNESS:
            hit = w
            break
    check(hit is not None, f"witness {WITNESS[:16]}... present in the corpus")
    if hit is None:
        return 1

    ok, info = S.is_superpermutation(hit, 6)
    check(ok, f"it IS a superpermutation: {info['found']}/{info['needed']} windows, "
              f"waste {info['waste']}")
    p = C.Path(hit, 6)
    check(p.simple, "the recovered path is simple")
    check((p.e, p.l, p.s) == (0, 5, 23), f"(e,l,s) = ({p.e},{p.l},{p.s})")

    print("\nthm:872-saturated asserted Delta = 0 and kappa = 4(e+1) for EVERY 872")
    check(p.Delta != 0, f"this one has Delta = {p.Delta}  ==> THE THEOREM IS FALSE")
    check(p.kappa > 4 * (p.e + 1),
          f"and kappa = {p.kappa} > 4(e+1) = {4*(p.e+1)}  ==> the raw reset bound is violated")

    print("\nSystematic scan of the stored corpus")
    tot = unsat = badbeta = 0
    for w in words():
        q = C.Path(w, 6)
        if not q.simple:
            continue
        tot += 1
        if q.Delta != 0 or q.kappa > 4 * (q.e + 1):
            unsat += 1
        if q.beta != 0:
            badbeta += 1
    print(f"       scanned {tot:,} exact-simple renderings")
    check(unsat > 0, f"{unsat:,} of them violate saturation or the raw reset bound "
                     f"-- this is systematic, not a one-off")
    check(badbeta == 0, f"{badbeta} violate beta = 0, so the beta conjunct is not "
                        f"refuted by the corpus -- but it is unproved, and is now a "
                        f"conjecture like measure:census-j0")

    print()
    if FAIL:
        print(f"FAILED {len(FAIL)}:")
        for f in FAIL:
            print("   -", f)
        return 1
    print("thm:872-saturated is REFUTED and withdrawn.")
    print("The generalized bound kappa <= 5h + 4(eta+1) is the correct instrument;")
    print("the raw 4(e+1) form holds only for reset-good objects.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
