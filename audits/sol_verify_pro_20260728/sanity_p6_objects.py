#!/usr/bin/env python3
"""Independent accounting/BP/reset sanity checks on retained n=6 words.

This deliberately does not use ``Path.blocks``: that legacy field groups
consecutive arcs by component, whereas the paper's current ``t_H`` counts
maximal weight-2 blocks.  We reconstruct those blocks directly from edge
weights and then distinguish their count ``t_H`` from chronological runs
``r_H``.
"""

from __future__ import annotations

import pathlib
import sys
from collections import Counter
from hashlib import sha256

PACKAGE = pathlib.Path(__file__).resolve().parents[2]
FIXTURES = pathlib.Path(__file__).resolve().parent / "fixtures"
sys.path.insert(0, str(PACKAGE / "src"))

from components import Path, genloop, wt  # noqa: E402


EXPECTED_FIXTURE_WORD_SHA256 = {
    "corpus-e0_l5": "c6cf10750ddabfe7ac3ed7a569ace35de29f8ef41156bcc5d4bac7cc08d6f3d9",
    "corpus-e1_l4": "2f26b76c2605e0fd616f0fb325d5886e2e9e5c517655ef665c8966c17813c2c0",
    "corpus-e2_l3": "24f695d409e2f9061cbdc687a91c6f3ec5363802b1145f9308e8ae2fe5dcaef6",
    "corpus-872-1": "4b736b3db1b061c35c9cd95659537f73e08e063a201a3b4a439b66f826bb22f3",
    "corpus-872-2": "d5d2a3bb512b3d27f2c0a83d315658f1619e4f91ac877155192896d4c968707d",
}


def maximal_weight2_blocks(p: Path) -> tuple[list[int], list[int]]:
    """Return the block-component word and weights between its blocks."""
    arc_components = [
        p.cid[p.comp[("L", genloop(arc[0]))]]
        for arc in p.arcs
    ]
    blocks: list[list[int]] = [[0]]
    boundary_weights: list[int] = []
    for arc_index in range(1, len(p.arcs)):
        w = wt(p.n, p.arcs[arc_index - 1][-1], p.arcs[arc_index][0])
        if w == 2:
            blocks[-1].append(arc_index)
        else:
            boundary_weights.append(w)
            blocks.append([arc_index])

    block_components: list[int] = []
    for block in blocks:
        comps = {arc_components[i] for i in block}
        assert len(comps) == 1, ("weight-2 block crosses D(P) components", comps)
        block_components.append(next(iter(comps)))
    assert len(boundary_weights) == len(blocks) - 1
    return block_components, boundary_weights


def check(name: str, word: str) -> dict[str, object]:
    p = Path(word.strip(), 6, strict=True)
    block_word, boundary_weights = maximal_weight2_blocks(p)

    t_h = Counter(block_word)
    r_h: Counter[int] = Counter()
    for i, component in enumerate(block_word):
        if i == 0 or block_word[i - 1] != component:
            r_h[component] += 1

    x_changes = sum(a != b for a, b in zip(block_word, block_word[1:]))
    eta_rev = sum(r - 1 for r in r_h.values())
    eta_int = sum(
        w - 2
        for w, a, b in zip(boundary_weights, block_word, block_word[1:])
        if a == b
    )
    eta_conn = sum(
        w - 3
        for w, a, b in zip(boundary_weights, block_word, block_word[1:])
        if a != b
    )

    assert set(t_h) == set(range(p.kappa))
    assert all(1 <= r_h[c] <= t_h[c] for c in t_h)
    assert eta_rev == x_changes - p.kappa + 1
    assert eta_conn + eta_int + eta_rev == p.eta
    assert all(w >= 3 for w in boundary_weights)

    good = {
        c for c, info in p.cinfo.items()
        if info["beta"] == 0 and info["Delta"] == 0
    }
    h = p.kappa - len(good)
    g = len(good)
    t_good = sum(t_h[c] for c in good)
    j_good = sum(t_h[c] - 1 for c in good)
    delta = p.e + p.l

    # Claim 1, reset inequality R1, BP, F1, and BP refinement (20).
    assert h <= p.Delta + p.beta
    assert g <= 4 * (1 + h + p.eta)
    assert p.kappa <= 5 * h + 4 * (p.eta + 1)
    assert t_good <= 4 * (1 + h + p.eta)
    assert p.Delta + delta >= 5
    assert j_good <= 4 * (p.Delta + delta - 5)

    result = {
        "length": p.length,
        "kappa": p.kappa,
        "blocks": len(block_word),
        "sum_r": sum(r_h.values()),
        "loops_H": sorted(len(info["loops"]) for info in p.cinfo.values()),
        "t_H": sorted(t_h.values()),
        "r_H": sorted(r_h.values()),
        "h": h,
        "g": g,
        "beta": p.beta,
        "Delta": p.Delta,
        "delta": delta,
        "eta": p.eta,
        "eta_conn": eta_conn,
        "eta_int": eta_int,
        "eta_rev": eta_rev,
        "t_good": t_good,
        "j_good": j_good,
    }
    print(name, result)
    return result


def main() -> int:
    data = PACKAGE / "data"
    cases = [
        ("Houston-872", (data / "houston_872_raw.txt").read_text()),
        ("campaign-873", (data / "superperm_n6_873.txt").read_text()),
    ]
    fixture_lines = [
        line.split(maxsplit=1)
        for line in (FIXTURES / "real_n6_objects.txt").read_text().splitlines()
        if line.strip()
    ]
    fixtures = {name: word for name, word in fixture_lines}
    assert fixtures.keys() == EXPECTED_FIXTURE_WORD_SHA256.keys()
    for name, expected in EXPECTED_FIXTURE_WORD_SHA256.items():
        word = fixtures[name]
        assert sha256(word.encode()).hexdigest() == expected
        cases.append((name, word))
    for name, word in cases:
        check(name, word)
    print(f"PASS: {len(cases)} real n=6 objects")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
