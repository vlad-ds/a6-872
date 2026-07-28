#!/usr/bin/env python3
"""Build the severity-ordered, one-to-one production prune inventory."""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CERT_DIR = ROOT / "certificates"
OUTPUT = ROOT / "PRUNE_INVENTORY.md"
ORDER = {"FAILED": 0, "INSUFFICIENT": 1, "CERTIFIED": 2, "INDEX": 3}


def field(text: str, name: str, default: str = "see certificate") -> str:
    patterns = (
        rf"^\*\*{re.escape(name)}:\*\*\s*(.+?)\s*$",
        rf"^{re.escape(name)}:\s*(.+?)\s*$",
    )
    for pattern in patterns:
        match = re.search(pattern, text, flags=re.MULTILINE)
        if match:
            return " ".join(match.group(1).split()).replace("|", r"\|")
    return default


def verdict(text: str) -> str:
    if re.search(r"^(?:\*\*)?Verdict:(?:\*\*)?\s*FAILED", text, re.MULTILINE):
        return "FAILED"
    if re.search(
        r"^(?:\*\*)?Verdict:(?:\*\*)?\s*INSUFFICIENT", text, re.MULTILINE
    ):
        return "INSUFFICIENT"
    if re.search(r"^\*\*Index verdict:\*\*", text, re.MULTILINE):
        return "INDEX"
    if re.search(r"^Verdict:\s*INDEX", text, re.MULTILINE):
        return "INDEX"
    if re.search(
        r"^(?:\*\*)?Verdict:(?:\*\*)?\s*CERTIFIED", text, re.MULTILINE
    ):
        return "CERTIFIED"
    raise ValueError("certificate has no recognized verdict")


def certificate_records() -> list[dict[str, str]]:
    records = []
    for path in sorted(CERT_DIR.glob("*.md")):
        if path.name.startswith("._"):
            continue
        text = path.read_text()
        records.append(
            {
                "name": path.name,
                "category": field(text, "Category"),
                "verdict": verdict(text),
            }
        )
    return sorted(records, key=lambda row: (ORDER[row["verdict"]], row["name"]))


def main() -> None:
    records = certificate_records()
    counts = Counter(row["verdict"] for row in records)
    lines = [
        "# Production prune inventory",
        "",
        "**Audit date:** 2026-07-28  ",
        "**Scope:** every production prune inventoried under the Sol-C round-2 "
        "brief  ",
        "**Reading rule:** FAILED first, then INSUFFICIENT, then CERTIFIED; "
        "INDEX files carry no independent verdict.",
        "",
        "The registry below is one-to-one with every non-AppleDouble Markdown "
        "file in `certificates/`. Five index documents replace earlier bundled "
        "certificates and point to one-site child certificates. Explicit "
        "fail-stopped tails that have no positive certificate are listed in "
        "the owning fragments and summarized below.",
        "",
        "## Certificate-document accounting",
        "",
        "| Verdict/role | Count |",
        "|---|---:|",
        f"| FAILED | {counts['FAILED']} |",
        f"| INSUFFICIENT | {counts['INSUFFICIENT']} |",
        f"| CERTIFIED per-site documents | {counts['CERTIFIED']} |",
        f"| INDEX only | {counts['INDEX']} |",
        f"| **Total** | **{len(records)}** |",
        "",
        "## Fifteen Risk-D owner classes",
        "",
        "| Owner | Local prune result | Exact boundary | Tier consequence |",
        "|---|---|---|---|",
        "| `cellclass:d4-l1s1j3-metric` | CERTIFIED | 17 J3 sites | "
        "bundle `L`; no promotion |",
        "| `cellclass:d4-l1s2j3-f1pp` | INSUFFICIENT | beta-zero "
        "`h=3,J_good=1` source/receipt absent | keep evidence gap; no "
        "promotion |",
        "| `cellclass:d4-l1s3j3-delta2` | INSUFFICIENT | beta-zero digest-only "
        "packet-key substitution | stop digest tail; no promotion |",
        "| `cellclass:d4-l2j1-column` | FAILED site, bounded rescue | "
        "`s1_full_hash.py` default wrongly includes four singleton kernels | "
        "credit only direct-singleton plus `[4,139)` replay; no promotion |",
        "| `cellclass:d4-l2j2-column` | FAILED S3-S6 artifacts | S3/S4 use "
        "registered recuts; S5/S6 are reopened | split row and wire repair "
        "gaps; S7/S8 bundle only |",
        "| `cellclass:d4-l2s1j2-metric` | CERTIFIED | packed l2 s1 consumer | "
        "bundle `L`; no promotion |",
        "| `cellclass:d4-l2s2j2-column-end` | CERTIFIED | packed l2 s2 "
        "consumer | bundle `L`; no promotion |",
        "| `cellclass:d4-l3s1-metric` | CERTIFIED, canonical | low-s l3 | "
        "shared bundle `L`; no promotion |",
        "| `cellclass:d4-l3s2` | CERTIFIED, canonical | low-s l3 | shared "
        "bundle `L`; no promotion |",
        "| `cellclass:d4-l3s3` | CERTIFIED, canonical | low-s l3 | shared "
        "bundle `L`; no promotion |",
        "| `cellclass:d4-l3s4` | CERTIFIED, canonical | low-s l3 | shared "
        "bundle `L`; no promotion |",
        "| `cellclass:d4-s1j2-twocolour` | CERTIFIED | twocolour s1 | bundle "
        "`L`; no promotion |",
        "| `cellclass:d4-s2j2-twocolour` | CERTIFIED | twocolour s2 | bundle "
        "`L`; no promotion |",
        "| `cellclass:d4-s3j2-twocolour` | CERTIFIED | twocolour s3 | bundle "
        "`L`; no promotion |",
        "| `cellclass:d4-s4j2-twocolour` | CERTIFIED | twocolour s4 | bundle "
        "`L`; no promotion |",
        "",
        "All fifteen retain the campaign-wide raw-to-packed forward-simulation "
        "obligation `gap:continuation-abstraction`; local prune preservation "
        "does not close O5.",
        "",
        "## Fail-stopped or unavailable tails",
        "",
        "- S3/S4/S5/S6 `(2,2),j=2` families stop at the failed sites named in "
        "`COLUMN_INVENTORY_FRAGMENT.md`; S3/S4 have separate registered recuts, "
        "while S5/S6 require new empty-aware replays.",
        "- The generic R0/R1 family stops at the completeness type gate; the "
        "five already-seen local sites remain insufficient and provider tails "
        "were not swept after stop.",
        "- The L1/S3 beta-zero packet-key chain stops at digest substitution; "
        "merge, solve, orbit, and physical-port consumers receive no positive "
        "credit.",
        "- The distributed L2/J1 default hash invocation stops at its invalid "
        "exact-complement scope. The separately bound singleton direct checks "
        "and intended two-loop replay rescue the cell, not that program point.",
        "- The L1/S2 `h=3,J_good=1` branch has no inspectable producer; it is an "
        "initialization/coverage gap rather than a demonstrated false zero.",
        "",
        "## Normative inventory fragments",
        "",
        "- [Four Risk-D owners](RISK_D_INVENTORY_FRAGMENT.md)",
        "- [Low-s l3 Risk-D owners](RISK_D_L3_LOW_FRAGMENT.md)",
        "- [Packed and twocolour Risk-D owners](RISK_D_TWOCOLOR_FRAGMENT.md)",
        "- [`(2,2),j=2` column](COLUMN_INVENTORY_FRAGMENT.md)",
        "- [l3 residual and kernel path](L3_INVENTORY_FRAGMENT.md)",
        "- [R0/R1 refinement path](R0R1_INVENTORY_FRAGMENT.md)",
        "",
        "Those fragments record exact production order, stopped tails, "
        "negative inventory findings, independently checked boundaries, and "
        "the owning-cell scope. O7 entries are symmetry quotients only; they "
        "are not relabelled as O6 evidence.",
        "",
        "## Complete severity-ordered certificate registry",
        "",
        "| Certificate | Category | Verdict/role |",
        "|---|---|---|",
    ]
    for row in records:
        lines.append(
            f"| [certificates/{row['name']}](certificates/{row['name']}) | "
            f"{row['category']} | {row['verdict']} |"
        )
    lines.extend(
        [
            "",
            "## Mechanical build result",
            "",
            "```json",
            json.dumps(
                {
                    "certificate_documents": len(records),
                    "verdict_counts": dict(sorted(counts.items())),
                },
                sort_keys=True,
            ),
            "```",
            "",
        ]
    )
    OUTPUT.write_text("\n".join(lines))
    print(
        json.dumps(
            {
                "certificate_documents": len(records),
                "verdict_counts": dict(sorted(counts.items())),
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
