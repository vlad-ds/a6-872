#!/usr/bin/env python3
"""Exhaustive n=6 check of the exact-W3 port premise used by pro-reset.

The load-bearing claim in PRO_RESET_PHASE_PACKET.md, L4, concerns a direct
boundary between blocks of two *different* reset-good incidence components:

    source block physical exit:       z
    target block physical start:      tau2(z_prime)
    source/target boundary loops:     Lambda(z), Lambda(z_prime)

Both boundary loops are full.  Since the components are different connected
components of the incidence graph, their class-vertex sets are disjoint.  Thus
every boundary to which L4 is applied satisfies the mechanically checkable
necessary conditions

    weight(z, tau2(z_prime)) == 3
    Inc(Lambda(z)) and Inc(Lambda(z_prime)) are disjoint.

This program enumerates the full ordered universe S_6 x S_6 (518,400 pairs),
not a catalogue of components.  Consequently it covers singleton stars and
arbitrary multi-loop reset-good components uniformly: component interiors have
already been eliminated by a necessary-condition reduction.

Run from the repository root:

    .venv/bin/python audits/sol_gaps_task_a_20260728/check_pro_reset_ports.py
"""

from __future__ import annotations

from collections import Counter
from itertools import permutations
import json
import pathlib
import sys


State = tuple[int, ...]
Loop = tuple[int, tuple[int, ...]]


def shift(state: State, amount: int = 1) -> State:
    amount %= len(state)
    return state[amount:] + state[:amount]


def tau2(state: State) -> State:
    """The proper weight-2 successor."""
    return state[2:] + (state[1], state[0])


def q_map(state: State) -> State:
    """Q fixes the first two symbols and rotates the final four."""
    return state[:2] + state[3:] + state[2:3]


def rotation_class(state: State) -> State:
    return min(shift(state, amount) for amount in range(len(state)))


def gen_loop(state: State) -> Loop:
    """Marked loop: (last symbol, rotation class of the other five)."""
    return state[-1], rotation_class(state[:-1])


def boundary_loop(cut_state: State) -> Loop:
    """Lambda(z) = genLoop(shift(z))."""
    return gen_loop(shift(cut_state))


def metric_weight(source: State, target: State) -> int:
    """Shortest append weight taking source to target."""
    n = len(source)
    for overlap in range(n - 1, 0, -1):
        if source[-overlap:] == target[:overlap]:
            return n - overlap
    return n


def q_orbit(state: State) -> frozenset[State]:
    return frozenset(
        (
            state,
            q_map(state),
            q_map(q_map(state)),
            q_map(q_map(q_map(state))),
        )
    )


def state_text(state: State) -> str:
    return "".join(map(str, state))


def loop_text(loop: Loop) -> str:
    marker, rest_class = loop
    return f"{marker}|{state_text(rest_class)}"


def sorted_counter(counter: Counter) -> dict[str, int]:
    return {str(key): counter[key] for key in sorted(counter)}


def main() -> int:
    states = list(permutations(range(1, 7)))
    assert len(states) == 720
    assert len(set(states)) == 720

    classes = sorted({rotation_class(state) for state in states})
    loops = sorted({gen_loop(state) for state in states})
    class_id = {rotation_class_: index for index, rotation_class_ in enumerate(classes)}
    loop_id = {loop: index for index, loop in enumerate(loops)}

    loop_classes: list[set[int]] = [set() for _ in loops]
    for state in states:
        loop_classes[loop_id[gen_loop(state)]].add(
            class_id[rotation_class(state)]
        )

    assert len(classes) == 120
    assert len(loops) == 144
    assert all(len(incidences) == 5 for incidences in loop_classes)

    # A cut after z removes the proper boundary transition
    # z -> tau2(z).  Its next loop is Lambda(z).
    proper_boundary_identity_failures = [
        state
        for state in states
        if gen_loop(tau2(state)) != boundary_loop(state)
    ]

    q_fourth_power_failures = [
        state
        for state in states
        if q_map(q_map(q_map(q_map(state)))) != state
    ]
    seen: set[State] = set()
    q_orbit_sizes = Counter()
    for state in states:
        if state in seen:
            continue
        orbit_list = []
        cursor = state
        while cursor not in orbit_list:
            orbit_list.append(cursor)
            cursor = q_map(cursor)
        assert cursor == state
        orbit = frozenset(orbit_list)
        seen.update(orbit)
        q_orbit_sizes[len(orbit)] += 1

    weight_histogram: Counter[int] = Counter()
    shared_class_histogram: Counter[int] = Counter()
    weight_shared_joint_histogram: Counter[tuple[int, int]] = Counter()
    exact_w3_shared_class_histogram: Counter[int] = Counter()
    exact_w3_by_source: Counter[State] = Counter()
    exact_w3_pairs = 0
    necessary_condition_pairs = 0
    necessary_same_q_orbit = 0
    necessary_exact_q_successor = 0
    counterexamples: list[dict[str, object]] = []
    necessary_pairs: list[tuple[State, State]] = []

    for source in states:
        source_loop = boundary_loop(source)
        source_inc = loop_classes[loop_id[source_loop]]

        for target_cut in states:
            target_loop = boundary_loop(target_cut)
            target_inc = loop_classes[loop_id[target_loop]]
            weight = metric_weight(source, tau2(target_cut))
            shared_classes = len(source_inc & target_inc)

            weight_histogram[weight] += 1
            shared_class_histogram[shared_classes] += 1
            weight_shared_joint_histogram[(weight, shared_classes)] += 1

            if weight != 3:
                continue

            exact_w3_pairs += 1
            exact_w3_by_source[source] += 1
            exact_w3_shared_class_histogram[shared_classes] += 1
            if shared_classes != 0:
                continue

            necessary_condition_pairs += 1
            necessary_pairs.append((source, target_cut))
            in_same_orbit = target_cut in q_orbit(source)
            is_exact_q_successor = target_cut == q_map(source)
            necessary_same_q_orbit += int(in_same_orbit)
            necessary_exact_q_successor += int(is_exact_q_successor)

            if not in_same_orbit:
                counterexamples.append(
                    {
                        "source_cut": state_text(source),
                        "target_cut": state_text(target_cut),
                        "source_boundary_loop": loop_text(source_loop),
                        "target_boundary_loop": loop_text(target_loop),
                        "metric_weight_to_target_start": weight,
                        "shared_boundary_loop_classes": shared_classes,
                        "q_orbit_of_source": sorted(
                            state_text(member) for member in q_orbit(source)
                        ),
                    }
                )

    per_source_exact_w3 = Counter(source for source, _ in necessary_pairs)
    distinct_ordered_boundary_loop_pairs = {
        (boundary_loop(source), boundary_loop(target))
        for source, target in necessary_pairs
    }

    # Structural/design invariants are prerequisites of the audit rather than
    # the theorem under test.
    assert not proper_boundary_identity_failures
    assert not q_fourth_power_failures
    assert q_orbit_sizes == Counter({4: 180})
    assert sum(weight_histogram.values()) == 518_400
    assert sum(shared_class_histogram.values()) == 518_400
    assert sum(weight_shared_joint_histogram.values()) == 518_400
    assert exact_w3_pairs == sum(exact_w3_shared_class_histogram.values())

    result = {
        "claim": (
            "Every direct exact-weight-3 boundary between different reset-good "
            "components has its two cut states in one Q-orbit."
        ),
        "scope": {
            "n": 6,
            "ordered_cut_state_pairs_enumerated": len(states) * len(states),
            "states": len(states),
            "rotation_classes": len(classes),
            "marked_loops": len(loops),
            "incidences_per_marked_loop": sorted(
                {len(incidences) for incidences in loop_classes}
            ),
            "component_sizes": "unrestricted; singleton and multi-loop alike",
            "reduction": (
                "An actual L4 boundary implies exact W3 and disjoint class sets "
                "for Lambda(source_cut) and Lambda(target_cut)."
            ),
        },
        "design_checks": {
            "proper_boundary_identity_failures": len(
                proper_boundary_identity_failures
            ),
            "q_fourth_power_failures": len(q_fourth_power_failures),
            "q_orbit_size_histogram": sorted_counter(q_orbit_sizes),
        },
        "full_pair_universe_histograms": {
            "metric_weight": sorted_counter(weight_histogram),
            "shared_boundary_loop_classes": sorted_counter(
                shared_class_histogram
            ),
            "metric_weight_x_shared_classes": {
                f"w={weight},shared={shared}": count
                for (weight, shared), count in sorted(
                    weight_shared_joint_histogram.items()
                )
            },
        },
        "exact_weight_3": {
            "ordered_pairs": exact_w3_pairs,
            "pairs_per_source_state_histogram": sorted_counter(
                Counter(exact_w3_by_source.values())
            ),
            "shared_boundary_loop_class_histogram": sorted_counter(
                exact_w3_shared_class_histogram
            ),
        },
        "pro_reset_l4_necessary_condition": {
            "ordered_pairs": necessary_condition_pairs,
            "pairs_per_source_state_histogram": sorted_counter(
                Counter(per_source_exact_w3.values())
            ),
            "distinct_ordered_boundary_loop_pairs": len(
                distinct_ordered_boundary_loop_pairs
            ),
            "same_q_orbit": necessary_same_q_orbit,
            "exactly_q_of_source": necessary_exact_q_successor,
            "counterexamples": counterexamples,
        },
        "verdict": "HOLDS" if not counterexamples else "FAILS",
    }

    print(json.dumps(result, indent=2, sort_keys=True))

    expected_path = pathlib.Path(__file__).with_name("expected_output.json")
    expected = json.loads(expected_path.read_text())
    if result != expected:
        print(
            f"ERROR: computed result does not match {expected_path.name}",
            file=sys.stderr,
        )
        return 1
    return 0 if not counterexamples else 1


if __name__ == "__main__":
    raise SystemExit(main())
