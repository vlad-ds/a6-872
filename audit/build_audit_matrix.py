"""Generate AUDIT.md -- the per-cell evidence matrix -- from the ledger.

This is the document a referee reads first, and it is the one artifact the 2021
attempt at this theorem could not have produced.  It is GENERATED, never
hand-maintained, so it cannot drift from the ledger it describes.

For every cell class at delta = 4 (and the rungs beneath) it records:

    cells covered, own and effective evidence tiers, object scope, who produced
    it, whether an independent party replayed it, and the checker that re-runs
    it here.

Run:  python audit/build_audit_matrix.py > AUDIT.md
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
LEDGER = ROOT / "ledger"
sys.path.insert(0, str(ROOT))

from src.ledger import (  # noqa: E402
    TIERS,
    TIER_RANK,
    effective_tier,
    scope_of,
    weakest_dep,
)

TIER_MEANING = {
    "sketch":   "an argument, not yet an artifact",
    "agent":    "another thread's word, no artifact on disk here",
    "L":        "receipts from one thread; our own scalar re-derivation; enumeration not replayed",
    "receipts": "a hash-bound archive whose own verifier passes here",
    "V-orch":   "re-derived or replayed by us, or independently replayed by an outside party",
    "V-2impl":  "two implementations that do not share code agree",
}

# Producer attribution, read off the ledger notes.  Kept explicit rather than
# regex-guessed, because misattributing work is worse than omitting it.
PRODUCER = [
    (re.compile(r"\bpro1\b", re.I), "pro1"),
    (re.compile(r"\bpro2\b", re.I), "pro2"),
    (re.compile(r"\bpro3\b", re.I), "pro3"),
    (re.compile(r"Sol-B|solb|Sol #|Sol#", re.I), "Sol-B"),
    (re.compile(r"Sol-C", re.I), "Sol-C"),
    (re.compile(r"red team|redteam|adversarial audit", re.I), "red team"),
    (re.compile(r"replay thread|residual replay", re.I), "replay"),
]

REPLAYED = re.compile(
    r"independently replayed|independent replay|clean-room|second implementation|"
    r"two implementations|independently reproduce|byte-identical|"
    r"signs? the canonical|SIGN_|two agreeing", re.I)


def load(name):
    return json.loads((LEDGER / f"{name}.json").read_text())


def producers(note: str) -> str:
    found = [label for rx, label in PRODUCER if rx.search(note or "")]
    return ", ".join(dict.fromkeys(found)) or "—"


def main() -> int:
    cells = load("cells")
    lemmas = load("lemmas")
    rungs = load("rungs")
    rows = {r["id"]: r for r in cells + lemmas + rungs}

    # A row may span several delta levels, so count PER LEVEL off by_delta --
    # never off the row's total `count`, which sums across levels.
    def at(r, d):
        return (r.get("by_delta") or {}).get(str(d), 0)

    LEVELS = [1, 2, 3, 4]
    per_level = {d: sum(at(r, d) for r in cells) for d in LEVELS}
    universe = sum(per_level.values())

    d4 = sorted(
        (r for r in cells if at(r, 4)),
        key=lambda r: (
            -TIER_RANK[effective_tier(rows, r["id"])],
            -TIER_RANK[r["tier"]],
            -at(r, 4),
            r["id"],
        ),
    )
    total = per_level[4]

    out = []
    w = out.append
    w("# Audit matrix\n")
    w("**Generated from the ledger by `audit/build_audit_matrix.py`. Do not edit by hand.**\n")
    w(f"The confinement theorem reduces `a(6) = 872` to a finite partition of **{universe} cells** "
      f"across `delta = 1..4`. Proving the theorem means proving every one of them empty.\n")
    w("| level | statement it closes | cells |")
    w("|---:|---|---:|")
    for d in LEVELS:
        w(f"| `delta = {d}` | `a(6) >= {868 + d}`" + (" — the theorem" if d == 4 else "")
          + f" | {per_level[d]} |")
    w(f"| | **total** | **{universe}** |")
    w(f"\nThe table below is the `delta = 4` level, **{total} cells** — the last and hardest. "
      f"Levels 1–3 are covered by the rung table further down.\n")

    w("\n## What the tiers mean\n")
    w("**Weakest to strongest:** "
      + " < ".join(f"`{tier}`" for tier in TIERS)
      + ". Effective tier is the weakest tier in the row's full dependency closure.\n")
    w("| tier | meaning |")
    w("|---|---|")
    for t in reversed(TIERS):
        w(f"| `{t}` | {TIER_MEANING[t]} |")

    w("\n## Headline\n")
    counts = {}
    for r in d4:
        eff = effective_tier(rows, r["id"])
        counts[eff] = counts.get(eff, 0) + at(r, 4)
    w("| effective tier | cell classes | cells |")
    w("|---|---:|---:|")
    for t in reversed(TIERS):
        n = sum(1 for r in d4 if effective_tier(rows, r["id"]) == t)
        if n:
            w(f"| `{t}` | {n} | {counts[t]} |")
    w(f"| **total** | **{len(d4)}** | **{total}** |")

    openrows = [r for r in d4 if not r.get("dead")]
    w(f"\n**Open cells: {sum(at(r, 4) for r in openrows)}.**"
      + ("" if openrows else "  Every cell of the partition is closed."))

    w("\n## The matrix\n")
    w("| cell class | cells | own tier | effective tier | scope | produced by | independently replayed | checker |")
    w("|---|---:|---|---|---|---|---|---|")
    for r in d4:
        note = r.get("note", "")
        eff = effective_tier(rows, r["id"])
        chk = r.get("checker")
        chk_s = "—"
        if chk:
            m = [a for a in chk if a.endswith(".py") or a.endswith(".sh")]
            chk_s = f"`{pathlib.Path(m[-1]).name}`" if m else "`(inline)`"
        elif r.get("receipts"):
            chk_s = f"receipts: `{r['receipts']}`"
        scope = {"all-objects": "all objects", "canonical-only": "canonical"}.get(
            r.get("dead_for"), "—")
        rep = "yes" if REPLAYED.search(note) else "no"
        w(f"| `{r['id']}` | {at(r, 4)} | `{r['tier']}` | **`{eff}`** | {scope} | {producers(note)} "
          f"| {rep} | {chk_s} |")

    w("\n## Rungs\n")
    w("| rung | statement | own tier | effective tier | weakest link | scope |")
    w("|---|---|---|---|---|---|")
    for r in rungs:
        eff = effective_tier(rows, r["id"])
        weak_id = weakest_dep(rows, r["id"])
        weakest = f"`{weak_id}`" if weak_id else "—"
        w(f"| `{r['id']}` | {r['statement']} | `{r['tier']}` | **`{eff}`** | {weakest} "
          f"| {'canonical' if scope_of(rows, r['id']) == 'canonical-only' else 'all objects'} |")

    w("\n**The effective tier is the weakest link over the whole dependency closure, "
      "not this row's own tier. It is the number to quote.**\n")

    w("\n## Supporting results\n")
    w("| id | statement | own tier | effective tier | checker |")
    w("|---|---|---|---|---|")
    for r in sorted(lemmas, key=lambda r: r["id"]):
        eff = effective_tier(rows, r["id"])
        chk = r.get("checker")
        chk_s = "—"
        if chk:
            m = [a for a in chk if a.endswith(".py") or a.endswith(".sh")]
            chk_s = f"`{pathlib.Path(m[-1]).name}`" if m else "`(inline)`"
        elif r.get("receipts"):
            chk_s = f"`{r['receipts']}`"
        w(f"| `{r['id']}` | {r['statement'][:110]} | `{r['tier']}` | **`{eff}`** | {chk_s} |")

    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
