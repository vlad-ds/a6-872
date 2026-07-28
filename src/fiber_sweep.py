"""Falsifier for the fiber-confinement hypothesis.

The 144-loop design is RESOLVABLE: for each marker m the 24 loops with marker m
partition the 120 rotation classes (verified 6/6).  P and Q fix z_1 (720/720), J moves
it (720/720).  So a CLEAN transfer cannot change the marker, and the hypothesis is:

    the active marker changes only at a PAID junction (overlength connector, or an
    anomaly-adjacent non-canonical junction).

A single marker change at a clean exact-weight-3 junction refutes it.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from components import load_cases, Path, wt

def sweep(p):
    """(marker changes, changes at a weight-3 junction, block markers)."""
    marks = [b["exit"][0] for b in p.blocks]
    # Compute each junction's weight DIRECTLY.  Indexing into p.crossings is wrong:
    # it holds only COMPONENT-crossing boundaries, so an internal splice shifts every
    # subsequent index.  That misalignment produced 16,973 phantom "violations" on a
    # multi-component corpus before it was caught.
    ch = w3 = 0
    for i in range(1, len(marks)):
        if marks[i] != marks[i - 1]:
            ch += 1
            a, b = p.blocks[i - 1], p.blocks[i]
            if wt(p.n, a["exit"], b["entry"]) != 3:
                continue
            # SCOPE, learned the hard way: the marker is pinned only across a weight-3
            # junction between FULL (reset-good) components -- that is the hypothesis of
            # the port theorem, which is what forces the transfer to be Q P^q.  Where a
            # deficient component is involved the transfer need not be clean and the
            # marker moves freely (measured: 18,736 such changes on the probe corpus).
            good = lambda c: p.cinfo[c]["Delta"] == 0 and p.cinfo[c]["beta"] == 0
            if good(a["comp"]) and good(b["comp"]):
                w3 += 1
    return ch, w3, marks

if __name__ == "__main__":
    print(f"{'witness':<32} {'e':>2} {'blocks':>6} {'fibers':>6} {'changes':>7}")
    bad = 0
    for name, n, word in load_cases():
        p = Path(word, n)
        ch, w3, marks = sweep(p)
        bad += w3
        print(f"  {name[:30]:<30} {p.e:>2} {len(marks):>6} {len(set(marks)):>6} {ch:>7}"
              f"{'   <-- CHANGE AT WEIGHT-3' if w3 else ''}")
    print(f"\nmarker changes at a clean weight-3 junction: {bad}  (any > 0 refutes the hypothesis)")
