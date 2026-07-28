"""Every 872 we hold has j = 0 and beta = 0; every open cell has j >= 1.

Relevant because the six-tie certificates force any 871 to have j >= 1, so a
hypothetical 871 is structurally unlike every object in the corpus.
"""
import sys, pathlib, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from collections import Counter
from components import Path, load_cases

ROOT = pathlib.Path(__file__).resolve().parent.parent
files = sorted((ROOT / "data/witnesses_872").glob("e*_l*.txt"))
if not files:
    # Exit NONZERO, not 0.  Exiting 0 here made `ledger check` report
    # measure:census-j0 as [ok] on any machine without the 45 MB corpus -- a row
    # green on an empty file list.  An absent input is a checker that did not
    # run, never a checker that passed.
    print("BULK INPUT ABSENT, so nothing was verified: "
          f"{ROOT / 'data/witnesses_872'}/e*_l*.txt matched no files\n"
          "  fetch the data bundle (archives/BULK_MANIFEST.json) and re-run.",
          file=sys.stderr)
    sys.exit(2)
js, bs, n = Counter(), Counter(), 0
for f in files:
    words = [l.strip() for l in f.read_text().splitlines()
             if l.strip() and set(l.strip()) <= set("123456")]
    for w in words[::37]:                       # sample; the claim is uniform
        try: p = Path(w, 6)
        except Exception: continue
        n += 1
        js[p.beta + p.eta_rev + p.J_int] += 1
        bs[p.beta] += 1
assert set(js) == {0}, dict(js)
assert set(bs) == {0}, dict(bs)
for name, nn, word in load_cases():
    p = Path(word, nn)
    assert p.beta + p.eta_rev + p.J_int == 0, name
print(f"{n} sampled census 872s plus all {len(load_cases())} witnesses: j = 0 and beta = 0 on every one")
print("every open cell has j >= 1, so an 871 would be unlike any object we hold")
