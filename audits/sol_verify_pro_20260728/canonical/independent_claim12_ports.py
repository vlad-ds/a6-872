#!/usr/bin/env python3
"""Independent finite audit of Pro Claim 12 at the cut-state interface.

This implementation does not import the package port code or the supplied P4
checker.  For every source exit cut state z in S_6 it constructs the six target
virtual-input cut states z' satisfying I(z') = O(z), recomputes marked-loop
incidence from permutations, and checks that the unique class-disjoint target
is Q(z).  It also checks that every such candidate really is an exact-W3
boundary from z to the target physical start tau2(z').
"""

from __future__ import annotations

from collections import Counter
from itertools import permutations
import json
from pathlib import Path


State = tuple[int, ...]
Loop = tuple[int, tuple[int, ...]]


def rotate(state: State, amount: int = 1) -> State:
    amount %= len(state)
    return state[amount:] + state[:amount]


def rotation_class(state: State) -> State:
    return min(rotate(state, amount) for amount in range(len(state)))


def marked_loop(state: State) -> Loop:
    return state[-1], rotation_class(state[:-1])


def boundary_loop(cut_state: State) -> Loop:
    return marked_loop(rotate(cut_state))


def tau2(cut_state: State) -> State:
    return cut_state[2:] + (cut_state[1], cut_state[0])


def q_map(cut_state: State) -> State:
    return cut_state[:2] + cut_state[3:] + cut_state[2:3]


def input_port(cut_state: State) -> tuple[int, int, int]:
    return cut_state[2:5]


def output_port(cut_state: State) -> tuple[int, int, int]:
    return cut_state[3:6]


def append_weight(source: State, target: State) -> int:
    for overlap in range(len(source) - 1, 0, -1):
        if source[-overlap:] == target[:overlap]:
            return len(source) - overlap
    return len(source)


def state_text(state: State) -> str:
    return "".join(map(str, state))


def main() -> int:
    states = [tuple(state) for state in permutations(range(1, 7))]
    classes = sorted({rotation_class(state) for state in states})
    loops = sorted({marked_loop(state) for state in states})

    loop_incidence: dict[Loop, set[State]] = {loop: set() for loop in loops}
    for state in states:
        loop_incidence[marked_loop(state)].add(rotation_class(state))

    failures: list[dict[str, object]] = []
    candidate_count = Counter()
    disjoint_count = Counter()
    exact_w3_count = Counter()
    same_marker_count = Counter()
    all_disjoint_targets: set[tuple[State, State]] = set()

    for source in states:
        source_loop = boundary_loop(source)
        out_port = output_port(source)
        candidates = [target for target in states if input_port(target) == out_port]
        disjoint = [
            target
            for target in candidates
            if not (
                loop_incidence[source_loop]
                & loop_incidence[boundary_loop(target)]
            )
        ]
        exact_w3 = [
            target
            for target in candidates
            if append_weight(source, tau2(target)) == 3
        ]
        same_marker = [
            target
            for target in candidates
            if boundary_loop(target)[0] == source_loop[0]
        ]

        candidate_count[len(candidates)] += 1
        disjoint_count[len(disjoint)] += 1
        exact_w3_count[len(exact_w3)] += 1
        same_marker_count[len(same_marker)] += 1
        all_disjoint_targets.update((source, target) for target in disjoint)

        expected = q_map(source)
        checks = {
            "six_virtual_input_candidates": len(candidates) == 6,
            "all_candidates_are_exact_w3": len(exact_w3) == 6,
            "two_same_marker_candidates": len(same_marker) == 2,
            "unique_class_disjoint_candidate": len(disjoint) == 1,
            "q_has_matching_port": input_port(expected) == out_port,
            "q_is_same_marker_mate": (
                expected in same_marker
                and boundary_loop(expected) != source_loop
            ),
            "q_is_unique_disjoint_target": disjoint == [expected],
        }
        if not all(checks.values()):
            failures.append(
                {
                    "source": state_text(source),
                    "expected_q_target": state_text(expected),
                    "candidate_targets": [state_text(target) for target in candidates],
                    "disjoint_targets": [state_text(target) for target in disjoint],
                    "same_marker_targets": [
                        state_text(target) for target in same_marker
                    ],
                    "checks": checks,
                }
            )

    q_orbits: set[frozenset[State]] = set()
    for state in states:
        orbit = frozenset(
            {
                state,
                q_map(state),
                q_map(q_map(state)),
                q_map(q_map(q_map(state))),
            }
        )
        q_orbits.add(orbit)

    result = {
        "implementation": (
            "fresh construction from S_6; no import from package or supplied P4 checker"
        ),
        "universe": {
            "states": len(states),
            "rotation_classes": len(classes),
            "marked_loops": len(loops),
            "incidences_per_loop": sorted(
                {len(incidence) for incidence in loop_incidence.values()}
            ),
            "q_orbits": len(q_orbits),
            "q_orbit_sizes": sorted({len(orbit) for orbit in q_orbits}),
        },
        "per_source_histograms": {
            "virtual_input_candidates": dict(sorted(candidate_count.items())),
            "exact_w3_candidates": dict(sorted(exact_w3_count.items())),
            "same_marker_candidates": dict(sorted(same_marker_count.items())),
            "class_disjoint_candidates": dict(sorted(disjoint_count.items())),
        },
        "class_disjoint_ordered_pairs": len(all_disjoint_targets),
        "failures": failures,
        "verdict": "HOLDS" if not failures else "FAILS",
    }
    normalized = json.loads(json.dumps(result, sort_keys=True))
    expected_path = Path(__file__).with_suffix(".expected.json")
    if expected_path.exists():
        expected = json.loads(expected_path.read_text())
        if normalized != expected:
            print(
                json.dumps(
                    {"expected": expected, "observed": normalized},
                    indent=2,
                    sort_keys=True,
                )
            )
            return 2

    print(json.dumps(normalized, indent=2, sort_keys=True))
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
