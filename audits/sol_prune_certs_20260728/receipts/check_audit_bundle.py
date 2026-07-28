#!/usr/bin/env python3
"""Fail-closed structural check for the completed Sol-C audit bundle."""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CERT_DIR = ROOT / "certificates"
EXPECTED = Path(__file__).with_name("audit_bundle.expected.json")
FRAGMENTS = (
    "RISK_D_INVENTORY_FRAGMENT.md",
    "RISK_D_L3_LOW_FRAGMENT.md",
    "RISK_D_TWOCOLOR_FRAGMENT.md",
    "COLUMN_INVENTORY_FRAGMENT.md",
    "L3_INVENTORY_FRAGMENT.md",
    "R0R1_INVENTORY_FRAGMENT.md",
)
REQUIRED_TOP = (
    "REPORT.md",
    "PRUNE_INVENTORY.md",
    "LEDGER_EDIT_SPEC.md",
    "TASK1_SOL_A_ROUND2_CROSSCHECK.md",
    "EXECUTION_LOG.md",
    "SHA256SUMS",
) + FRAGMENTS
CERT_LINK = re.compile(r"certificates/([A-Za-z0-9._-]+\.md)")
OWNER = re.compile(r"`(cellclass:d4-[^`]+)`")


def classify(text: str) -> str:
    if re.search(r"^(?:\*\*)?Verdict:(?:\*\*)?\s*FAILED", text, re.M):
        return "FAILED"
    if re.search(r"^(?:\*\*)?Verdict:(?:\*\*)?\s*INSUFFICIENT", text, re.M):
        return "INSUFFICIENT"
    if re.search(r"^\*\*Index verdict:\*\*", text, re.M):
        return "INDEX"
    if re.search(r"^Verdict:\s*INDEX", text, re.M):
        return "INDEX"
    if re.search(r"^(?:\*\*)?Verdict:(?:\*\*)?\s*CERTIFIED", text, re.M):
        return "CERTIFIED"
    raise AssertionError("unclassified certificate")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    certs = {
        path.name: path.read_text()
        for path in CERT_DIR.glob("*.md")
        if not path.name.startswith("._")
    }
    verdicts = Counter(classify(text) for text in certs.values())

    inventory = (ROOT / "PRUNE_INVENTORY.md").read_text()
    inventory_links = set(CERT_LINK.findall(inventory))
    all_cert_names = set(certs)

    fragment_links = set()
    missing_fragment_links = []
    for name in FRAGMENTS:
        text = (ROOT / name).read_text()
        links = set(CERT_LINK.findall(text))
        fragment_links.update(links)
        missing_fragment_links.extend(
            f"{name}:{link}" for link in sorted(links - all_cert_names)
        )

    index_child_links = set()
    for name, text in certs.items():
        if classify(text) == "INDEX":
            index_child_links.update(CERT_LINK.findall(text))
    missing_index_children = sorted(index_child_links - all_cert_names)

    owners = set(OWNER.findall(inventory))
    appledouble = [
        str(path.relative_to(ROOT))
        for path in ROOT.rglob("._*")
        if path.is_file()
    ]
    required_missing = [name for name in REQUIRED_TOP if not (ROOT / name).is_file()]
    task1_pending = "**Status:** PENDING" in (
        ROOT / "TASK1_SOL_A_ROUND2_CROSSCHECK.md"
    ).read_text()

    result = {
        "appledouble_files": len(appledouble),
        "certificate_documents": len(certs),
        "fragment_certificate_links": len(fragment_links),
        "index_child_links": len(index_child_links),
        "inventory_extra_certificates": len(inventory_links - all_cert_names),
        "inventory_missing_certificates": len(all_cert_names - inventory_links),
        "inventory_unique_certificate_links": len(inventory_links),
        "missing_fragment_links": len(missing_fragment_links),
        "missing_index_children": len(missing_index_children),
        "required_top_level_missing": len(required_missing),
        "risk_d_owner_ids": len(owners),
        "task1_pending": task1_pending,
        "verdict_counts": dict(sorted(verdicts.items())),
    }
    result["status"] = (
        "PASS"
        if result
        == {
            "appledouble_files": 0,
            "certificate_documents": 208,
            "fragment_certificate_links": result["fragment_certificate_links"],
            "index_child_links": result["index_child_links"],
            "inventory_extra_certificates": 0,
            "inventory_missing_certificates": 0,
            "inventory_unique_certificate_links": 208,
            "missing_fragment_links": 0,
            "missing_index_children": 0,
            "required_top_level_missing": 0,
            "risk_d_owner_ids": 15,
            "task1_pending": True,
            "verdict_counts": {
                "CERTIFIED": 190,
                "FAILED": 6,
                "INDEX": 5,
                "INSUFFICIENT": 7,
            },
        }
        else "FAIL"
    )

    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    print(rendered, end="")
    if args.check:
        assert result == json.loads(EXPECTED.read_text())


if __name__ == "__main__":
    main()
