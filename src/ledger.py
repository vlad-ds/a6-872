"""The claim ledger: a claim is a row here, or it does not exist.

WHY THIS EXISTS
---------------
A cold-context audit of this campaign found the failure mode is not carelessness but
a *systematic* upward bias: section bodies were consistently more honest than their
summaries, and index lines rounded "conditional / agent-verified / uncertified" up to
"unconditional / independent / rigorous".  Five separate errors were one failure in
different costumes -- a claim asserted as prose, decoupled from its evidence, upgraded
slightly at each retelling.  Proof it was systematic and not anecdotal: the count of
open cells appeared in our own docs as 140, 130 and 91 simultaneously.

A systematic bias is not fixed by discipline.  It is fixed by deleting the writing
step.  So:

    * every claim is a row with an evidence TIER drawn from a closed vocabulary;
    * every row names its DEPS, and `render` propagates the WEAKEST tier in the
      dependency closure upward;
    * the summary tables in docs/ are GENERATED between markers, never typed.

"Conditional on Lemmas 1-3" then appears in the ladder because a dependency edge
exists, not because somebody remembered to write the weaker word.

TIERS, weakest to strongest.  The ordering is the whole point.
    sketch      an argument with a known gap
    agent       produced by a subagent or outside thread; no receipts in this repo
    L           receipts from one thread plus our scalar re-derivation; the
                enumeration itself is not replayed here
    receipts    outside result whose receipts are here and re-summed (bookkeeping
                verified; the ENGINE is neither re-run nor read)
    V-orch      reproduced by the orchestrator in this repo
    V-2impl     two implementations sharing no code agree, at DIFFERENT node counts

`V-2impl` demands different node counts on purpose: two nominally independent engines
in this campaign reported identical counts (3,490 and 285,963), which is code-level
rather than search-tree-level independence.

USAGE
    python src/ledger.py validate     # schema + dependency closure + checkers exist
    python src/ledger.py show         # the ladder, with effective tiers
    python src/ledger.py render       # rewrite generated blocks in docs/
    python src/ledger.py check        # run every row's checker argv

TRUSTED INPUT -- WHAT `validate` DOES NOT DO
The ledger JSON and the checker programs it names are TRUSTED INPUTS, bound to a
release by the git commit hash and, for out-of-tree data, by the sha256 entries
in archives/BULK_MANIFEST.json.  `validate` is a STRUCTURAL check: schema,
dependency closure, tier and scope propagation, cell-count coverage.  It cannot
bind a checker's argv to what that checker actually verifies -- a row whose
checker had been swapped for `/bin/true` is still structurally well-formed.
Semantic binding is the job of the audit artifacts (AUDIT.md, audits/, verify/
and the per-row `dead_for` evidence) read against the hash-pinned tree.
`validate && check` green is a necessary, not a sufficient, condition on the
evidence.
"""

from __future__ import annotations

import json
import shlex
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LEDGER = ROOT / "ledger"

# weakest first -- `effective tier` is the min over the dependency closure
TIERS = ["sketch", "agent", "L", "receipts", "V-orch", "V-2impl"]
TIER_RANK = {t: i for i, t in enumerate(TIERS)}

BEGIN = "<!-- LEDGER:{name}:BEGIN -->"
END = "<!-- LEDGER:{name}:END -->"

# Cells per deficiency level, from profile_table.confinement_cells(delta, drop_l0=False).
# Hard-coded on purpose: the ledger must be able to detect that the enumerator changed
# under it, which it cannot do if it asks the enumerator what the answer is.
TOTAL_CELLS = {1: 8, 2: 26, 3: 60, 4: 115}


def load() -> dict:
    rows: dict = {}
    if not LEDGER.exists():
        return rows
    # Skip AppleDouble sidecars.  macOS writes a binary "._name" beside every
    # file on filesystems without extended-attribute support (exFAT, FAT), and a
    # bare *.json glob swallows them, failing with a UnicodeDecodeError.  Found
    # by copying the repository to an exFAT drive for external review.
    for f in sorted(p for p in LEDGER.glob("*.json")
                    if not p.name.startswith("._")):
        for row in json.loads(f.read_text()):
            if row["id"] in rows:
                raise SystemExit(f"duplicate ledger id: {row['id']} (in {f.name})")
            row["_file"] = f.name
            rows[row["id"]] = row
    return rows


def effective_tier(rows: dict, rid: str, seen: frozenset = frozenset()) -> str:
    """Weakest tier over the dependency closure.  Cycles are a validation error."""
    if rid in seen:
        raise SystemExit(f"dependency cycle through {rid}")
    row = rows.get(rid)
    if row is None:
        raise SystemExit(f"unknown dependency: {rid}")
    worst = row["tier"]
    for d in row.get("deps", []):
        t = effective_tier(rows, d, seen | {rid})
        if TIER_RANK[t] < TIER_RANK[worst]:
            worst = t
    return worst


def dep_closure(rows: dict, rid: str, seen: frozenset = frozenset()) -> set:
    """Every row `rid` transitively rests on, excluding itself."""
    out = set()
    for d in rows[rid].get("deps", []):
        if d in seen:
            continue
        out.add(d)
        out |= dep_closure(rows, d, seen | {rid, d})
    return out


def scope_of(rows: dict, rid: str) -> str:
    """`canonical-only` if ANY dead cell class in the closure was emptied via the
    L1 normal form -- that conditionality propagates exactly like a tier does."""
    ids = {rid} | dep_closure(rows, rid)
    for i in ids:
        if rows[i].get("kind") == "cellclass" and rows[i].get("dead_for") == "canonical-only":
            return "canonical-only"
    return "all-objects"


def weakest_dep(rows: dict, rid: str) -> str | None:
    """Which dependency is dragging the effective tier down -- for the prose."""
    row = rows[rid]
    own = row["tier"]
    eff = effective_tier(rows, rid)
    if eff == own:
        return None
    for d in row.get("deps", []):
        if effective_tier(rows, d) == eff:
            return d
    return None


_BULK_CACHE = None


def _bulk() -> set:
    """Paths that live in the Zenodo data bundle rather than in git.

    Returning an EMPTY set on a missing manifest is deliberate: the
    absence of the manifest must make validation stricter, never
    laxer.  A bulk path is excused only by an explicit hashed entry.
    """
    global _BULK_CACHE
    if _BULK_CACHE is None:
        p = ROOT / "archives" / "BULK_MANIFEST.json"
        try:
            _BULK_CACHE = {e["path"] for e in
                           json.loads(p.read_text())["entries"]
                           if e.get("sha256")}
        except Exception:
            _BULK_CACHE = set()
    return _BULK_CACHE


def cmd_validate(rows: dict) -> int:
    bad = []
    for rid, row in rows.items():
        for field in ("id", "kind", "statement", "tier"):
            if field not in row:
                bad.append(f"{rid}: missing '{field}'")
        if row.get("tier") not in TIER_RANK:
            bad.append(f"{rid}: tier {row.get('tier')!r} not in {TIERS}")
        for d in row.get("deps", []):
            if d not in rows:
                bad.append(f"{rid}: dep '{d}' does not exist")
        receipt_value = row.get("receipts")
        if receipt_value is None:
            receipt_paths = []
        elif isinstance(receipt_value, str) and receipt_value:
            receipt_paths = [receipt_value]
        elif (isinstance(receipt_value, list)
              and all(isinstance(p, str) and p
                      for p in receipt_value)):
            receipt_paths = receipt_value
        else:
            receipt_paths = []
            bad.append(f"{rid}: receipts must be a non-empty path "
                       f"or a list of non-empty paths, got "
                       f"{receipt_value!r}")
        # A receipt must be a FILE.  A bare `exists()` accepted "." -- the
        # repository root -- as a receipt for any row, which is a no-op evidence
        # substitution.  A directory counts only where the row says so.
        declared_dirs = set(row.get("receipt_dirs") or [])
        for receipt_path in receipt_paths:
            target = ROOT / receipt_path
            if target.is_file():
                continue
            if target.is_dir():
                if receipt_path in declared_dirs:
                    continue
                bad.append(f"{rid}: receipts path is a directory and is not "
                           f"listed in this row's 'receipt_dirs': "
                           f"{receipt_path}")
                continue
            if receipt_path in _bulk():
                continue      # in the data bundle, hash-bound
            bad.append(f"{rid}: receipts path missing and NOT in "
                       f"archives/BULK_MANIFEST.json: "
                       f"{receipt_path}")
        # A claim at `receipts` or above must say how it can be re-checked.  A `rung` is
        # exempt: it asserts nothing beyond its dependency closure, so its
        # evidence IS its deps -- and a rung with no deps is itself an error.
        # A dead cell class must say WHICH objects it is empty of.  `canonical-only`
        # means it was emptied through the L1 normal form, which is NOT cell-preserving:
        # such a class may be re-entered by a metric object of the same delta.  Only the
        # union over a whole delta level is then a sound conclusion.
        # `count` feeds the generated cells table and `by_delta` feeds the rung
        # coverage sum, so both must be nonnegative integers and must agree when
        # both are present.  Neither was checked: count = -999 and count =
        # "banana" both validated.
        count = row.get("count")
        count_ok = (isinstance(count, int) and not isinstance(count, bool)
                    and count >= 0)
        if count is not None and not count_ok:
            bad.append(f"{rid}: count must be a nonnegative integer, "
                       f"got {count!r}")
        by_delta = row.get("by_delta")
        if by_delta is not None:
            if not isinstance(by_delta, dict) or not all(
                    isinstance(v, int) and not isinstance(v, bool) and v >= 0
                    for v in by_delta.values()):
                bad.append(f"{rid}: by_delta must map delta -> nonnegative "
                           f"integer, got {by_delta!r}")
            elif count_ok and sum(by_delta.values()) != count:
                bad.append(f"{rid}: by_delta sums to {sum(by_delta.values())} "
                           f"but count is {count}")
        if row.get("kind") == "cellclass" and row.get("dead"):
            if row.get("dead_for") not in ("all-objects", "canonical-only"):
                bad.append(f"{rid}: dead cell class needs dead_for "
                           f"'all-objects' or 'canonical-only', got {row.get('dead_for')!r}")
            # The scope lives in `dead_for`; the human-readable statement must
            # not outrun it.  cellclass:d4-l3s1-metric kept reading
            # "METRIC/all-object UNSAT" after its all-object label had been
            # withdrawn, leaving the machine field and the prose in conflict.
            if (row.get("dead_for") == "canonical-only"
                    and "all-object" in row.get("statement", "").lower()):
                bad.append(f"{rid}: dead_for is 'canonical-only' but the "
                           f"statement still claims an all-object kill")
        if row.get("kind") == "rung":
            if not row.get("deps"):
                bad.append(f"{rid}: a rung must have deps -- it is nothing but its deps")
            status = row.get("status", "claimed")
            if status not in ("claimed", "reopened"):
                bad.append(f"{rid}: rung status must be 'claimed' or 'reopened', "
                           f"got {status!r}")
            # A rung asserts a whole delta LEVEL is empty, so the cell classes in its
            # closure must account for every cell at that level.  This is the check that
            # would have caught rung:870 resting on cellclass:s0 without naming it --
            # which stayed invisible only because a weaker dep masked it.
            d = row.get("closes_delta")
            if d is None:
                bad.append(f"{rid}: a rung must declare closes_delta")
            elif d not in TOTAL_CELLS:
                # An unsupported level silently DISABLED the coverage check
                # below, because TOTAL_CELLS.get(d) returned None and the
                # `want is not None` guard then skipped it.  A delta with no
                # census is not a level this ledger can close.
                bad.append(f"{rid}: closes_delta {d!r} has no cell census -- "
                           f"TOTAL_CELLS covers {sorted(TOTAL_CELLS)}")
            else:
                closure = dep_closure(rows, rid)
                got = sum(rows[c].get("by_delta", {}).get(str(d), 0)
                          for c in closure if rows[c].get("kind") == "cellclass")
                want = TOTAL_CELLS.get(d)
                if want is not None and got != want:
                    bad.append(f"{rid}: closure covers {got} of {want} cells at "
                               f"delta={d} -- {want-got} unaccounted")
                # An adversarial audit (audits/redteam_2) showed this validator
                # accepting four SEMANTICALLY DESTRUCTIVE mutations -- it checked
                # schema and scalar totals, not meaning.  Two of the four were
                # structural and are now caught here.  The other two (redistributing
                # counts between rows, retagging every canonical kill as all-object)
                # cannot be caught from the ledger alone and are checked by
                # src/verify_d4_priced.py and by the per-row `dead_for` evidence.
                #
                # (a) A rung asserting a delta LEVEL is empty cannot rest on a
                #     cellclass at that level that is still recorded OPEN.
                still_open = sorted(
                    c for c in closure
                    if rows[c].get("kind") == "cellclass"
                    and rows[c].get("by_delta", {}).get(str(d), 0) > 0
                    and not rows[c].get("dead"))
                declared_open = sorted(row.get("open_cells", []))
                if status == "claimed" and still_open:
                    bad.append(f"{rid}: closure contains OPEN cell classes at "
                               f"delta={d}: {still_open}")
                if status == "reopened" and not still_open:
                    bad.append(f"{rid}: status is reopened but its closure has no "
                               f"open cell classes at delta={d}")
                if status == "reopened" and declared_open != still_open:
                    bad.append(f"{rid}: reopened rung declares open_cells "
                               f"{declared_open}, but closure contains {still_open}")
                if status == "reopened":
                    non_sketch_open = [
                        c for c in still_open if effective_tier(rows, c) != "sketch"
                    ]
                    if non_sketch_open:
                        bad.append(f"{rid}: reopened cells must be fail-closed at "
                                   f"effective tier sketch: {non_sketch_open}")
                    if effective_tier(rows, rid) != "sketch":
                        bad.append(f"{rid}: reopened rung must be effective sketch, "
                                   f"got {effective_tier(rows, rid)}")
                if status == "claimed" and declared_open:
                    bad.append(f"{rid}: claimed rung must not declare open_cells")
                # (b) Canonical-only kills give an all-object bound ONLY through
                #     scope:canonical-suffices.  Deleting that edge used to validate.
                canonical = sorted(
                    c for c in closure
                    if rows[c].get("kind") == "cellclass"
                    and rows[c].get("dead_for") == "canonical-only")
                if canonical and "scope:canonical-suffices" not in closure:
                    bad.append(
                        f"{rid}: rests on {len(canonical)} canonical-only cell "
                        f"class(es) but scope:canonical-suffices is not in its "
                        f"dependency closure -- the bridge to an all-object bound "
                        f"is missing (e.g. {canonical[0]})")
        elif TIER_RANK[row.get("tier", "sketch")] >= TIER_RANK["receipts"] \
                and not row.get("checker") and not row.get("receipts"):
            bad.append(f"{rid}: tier {row['tier']} needs a checker or receipts")
    for rid in rows:
        effective_tier(rows, rid)          # raises on cycles / unknown deps
    for b in bad:
        print(f"  FAIL {b}")
    print(f"{len(rows)} rows, {len(bad)} problems")
    return 1 if bad else 0


def cmd_show(rows: dict) -> int:
    print(f"  {'id':<26} {'own':<9} {'effective':<9} statement")
    for rid in sorted(rows):
        row = rows[rid]
        eff = effective_tier(rows, rid)
        flag = "" if eff == row["tier"] else f"  <- weakened by {weakest_dep(rows, rid)}"
        print(f"  {rid:<26} {row['tier']:<9} {eff:<9} {row['statement'][:60]}{flag}")
    return 0


def render_block(rows: dict, name: str) -> str:
    if name == "ladder":
        out = ["| claim | status | rests on |", "|---|---|---|"]
        for rid in sorted(rows):
            row = rows[rid]
            if row["kind"] != "rung":
                continue
            eff = effective_tier(rows, rid)
            w = weakest_dep(rows, rid)
            rests = "—" if not row.get("deps") else ", ".join(f"`{d}`" for d in row["deps"])
            note = f" (weakest: `{w}`)" if w else ""
            sc = scope_of(rows, rid)
            scn = "" if sc == "all-objects" else ", canonical objects only"
            out.append(f"| **{row['statement']}** | `{eff}`{note}{scn} | {rests} |")
        return "\n".join(out)
    if name == "cells":
        tot = sum(r.get("count", 0) for r in rows.values() if r["kind"] == "cellclass")
        dead = sum(r.get("count", 0) for r in rows.values()
                   if r["kind"] == "cellclass" and r.get("dead"))
        out = ["| cell class | count | verdict | empty of | tier |", "|---|---|---|---|---|"]
        for rid in sorted(rows):
            row = rows[rid]
            if row["kind"] != "cellclass":
                continue
            out.append(f"| {row['statement']} | {row.get('count','?')} | "
                       f"{'dead' if row.get('dead') else '**open**'} | "
                       f"{row.get('dead_for','—') if row.get('dead') else '—'} | "
                       f"`{effective_tier(rows, rid)}` |")
        out.append(f"| **total** | **{tot}** | {dead} dead, **{tot-dead} open** | |")
        return "\n".join(out)
    raise SystemExit(f"unknown block: {name}")


def cmd_render(rows: dict) -> int:
    touched = 0
    for doc in sorted((ROOT / "docs").glob("*.md")):
        text = doc.read_text()
        orig = text
        for name in ("ladder", "cells"):
            b, e = BEGIN.format(name=name), END.format(name=name)
            if b in text and e in text:
                i, k = text.index(b) + len(b), text.index(e)
                text = text[:i] + "\n" + render_block(rows, name) + "\n" + text[k:]
        if text != orig:
            doc.write_text(text)
            touched += 1
            print(f"  rendered {doc.name}")
    print(f"{touched} document(s) updated")
    return 0


def _resolve(argv):
    """Substitute the @PY token with THIS interpreter.

    The published ledger stores `@PY` rather than an absolute
    virtualenv path, so a checker runs wherever the package is
    unpacked.  See tools/sync_from_campaign.py.

    The token also appears INSIDE `sh -c` blobs, where it is
    one word of a shell command rather than a whole argv
    element; substituting only exact matches left those rows
    dying on `@PY: command not found`.
    """
    q = shlex.quote(sys.executable)
    return [sys.executable if a == "@PY"
            else a.replace("@PY", q) for a in argv]


def cmd_check(rows: dict) -> int:
    # `--needs core` runs only checkers whose inputs ship in a bare clone.
    # Without it a fresh clone reports dozens of failures that mean nothing
    # except that the 541 MB data bundle has not been fetched.  Rows that are
    # SKIPPED are printed one per line with the layer they need, and counted in
    # the summary, so a narrower run can never look like a wider one.
    want = None
    for i, a in enumerate(sys.argv):
        if a == "--needs" and i + 1 < len(sys.argv):
            want = sys.argv[i + 1]
    fails = skipped = ran = 0
    for rid in sorted(rows):
        row = rows[rid]
        argv = row.get("checker")
        if not argv:
            continue
        if want and row.get("checker_needs") != want:
            skipped += 1
            print(f"  [skip] {rid}: needs {row.get('checker_needs')} data, "
                  f"not run at --needs {want}")
            continue
        ran += 1
        r = subprocess.run(_resolve(argv), cwd=ROOT, capture_output=True, text=True)
        ok = r.returncode == 0
        fails += not ok
        print(f"  [{'ok  ' if ok else 'FAIL'}] {rid}: {' '.join(argv)}")
        if not ok:
            print("        " + (r.stdout + r.stderr).strip().splitlines()[-1][:160])
    print(f"{ran} checker(s) run, {fails} failed, {skipped} skipped (their data is not in a bare clone; see archives/BULK_MANIFEST.json)")
    return 1 if fails else 0


def main() -> int:
    rows = load()
    cmd = sys.argv[1] if len(sys.argv) > 1 else "show"
    return {"validate": cmd_validate, "show": cmd_show,
            "render": cmd_render, "check": cmd_check}[cmd](rows)


if __name__ == "__main__":
    sys.exit(main())
