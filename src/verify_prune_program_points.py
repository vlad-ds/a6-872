"""Finite regressions for the program-point prune-simulation theorem.

Ledger row:

    thm:prune-program-point-simulation

The mathematical claim is the elementary induction stated in the ledger:

* an initial live raw prefix has a carrier;
* every implementation expansion maps each current carrier to a carrier at the
  next program point;
* every prune in the actual production order leaves at least one carrier in
  every reachable incoming frontier;
* a terminal carrier reaches acceptance.

Those four obligations preserve the assertion "the current reachable frontier
contains a carrier" through the literal interleaving of expansions and prunes.
This file is finite corroboration and mutation testing of that induction.  It
does not prove any production prune safe, inventory prune sites, or replace a
filled SUB/INV/BND/direct certificate.

The first regression also records why Pro Claim 8, as originally written, was
insufficiently formal.  Theorem 8.1 supplies a transition only from alpha(u).
If a prune replaces alpha(u) by a different record called a "carrier", a new
axiom must connect that replacement carrier to the next implementation
expansion.  The finite model below satisfies S1--S3 and the stated prune
preservation implication while the pruned language is empty.  It is a
countermodel to the written axioms unless "carrier" is itself defined to include
the missing program-point expansion property.

Run:

    python3 -B src/verify_prune_program_points.py
"""

from __future__ import annotations

from itertools import product
from typing import Union


FAILURES: list[str] = []


def check(condition: bool, message: str) -> None:
    print(f"  [{'ok  ' if condition else 'FAIL'}] {message}")
    if not condition:
        FAILURES.append(message)


def bit_values(mask: int, size: int):
    for value in range(size):
        if mask >> value & 1:
            yield value


def image(frontier: int, edges: int, size: int) -> int:
    """The exhaustive successor frontier for a finite Step relation."""

    result = 0
    for source in bit_values(frontier, size):
        for target in range(size):
            if edges >> (source * size + target) & 1:
                result |= 1 << target
    return result


def expansion_closed(
    frontier: int,
    carriers: int,
    next_frontier: int,
    next_carriers: int,
    edges: int,
    size: int,
) -> bool:
    """Every current carrier has an implemented successor carrier."""

    targets = next_frontier & next_carriers
    for source in bit_values(frontier & carriers, size):
        row = (edges >> (source * size)) & ((1 << size) - 1)
        if not row & targets:
            return False
    return True


def build_local_transitions(size: int):
    """Exhaust all local expansion and prune transitions on ``size`` records.

    A state is ``(reachable_frontier, carrier_relation_fibre)``.  Carrier
    fibres may contain several records, so this includes non-functional
    relations.  For expansions, every finite Step relation is enumerated and
    the outgoing frontier is its exact image.  For prunes, every retained
    subset and every post-site carrier fibre is enumerated.
    """

    bound = 1 << size
    states = tuple((frontier, carriers) for frontier in range(bound)
                   for carriers in range(bound))
    expand: dict[tuple[int, int], set[tuple[int, int]]] = {
        state: set() for state in states
    }
    prune: dict[tuple[int, int], set[tuple[int, int]]] = {
        state: set() for state in states
    }

    for frontier, carriers in states:
        for edges in range(1 << (size * size)):
            next_frontier = image(frontier, edges, size)
            for next_carriers in range(bound):
                if expansion_closed(
                    frontier,
                    carriers,
                    next_frontier,
                    next_carriers,
                    edges,
                    size,
                ):
                    expand[(frontier, carriers)].add(
                        (next_frontier, next_carriers)
                    )

        retained = frontier
        while True:
            for next_carriers in range(bound):
                preserved = not (frontier & carriers) or bool(
                    retained & next_carriers
                )
                if preserved:
                    prune[(frontier, carriers)].add(
                        (retained, next_carriers)
                    )
            if retained == 0:
                break
            retained = (retained - 1) & frontier

    return states, expand, prune


def exhaustive_program_point_regression() -> dict[str, int]:
    """Check all short expansion/prune schedules over one to three records."""

    schedule_count = 0
    reached_state_count = 0
    terminal_acceptance_checks = 0
    nonfunctional_reachable = 0
    bad_initial_states = 0
    empty_reachable_sets = 0
    lost_carrier_states = 0
    bad_terminal_acceptance = 0

    for size in range(1, 4):
        states, expand, prune = build_local_transitions(size)
        initial = {
            state for state in states if state[0] & state[1]
        }
        for length in range(0, 6):
            for schedule in product("EP", repeat=length):
                schedule_count += 1
                reached = set(initial)
                bad_initial_states += sum(
                    not (frontier & carriers)
                    for frontier, carriers in reached
                )
                for operation in schedule:
                    relation = expand if operation == "E" else prune
                    reached = {
                        successor
                        for state in reached
                        for successor in relation[state]
                    }
                    empty_reachable_sets += not reached
                    lost_carrier_states += sum(
                        not (frontier & carriers)
                        for frontier, carriers in reached
                    )

                reached_state_count += len(reached)
                nonfunctional_reachable += sum(
                    bin(carriers).count("1") > 1
                    for _frontier, carriers in reached
                )
                for frontier, carriers in reached:
                    # Terminal acceptance completeness: every terminal carrier
                    # accepts.  Enumerate every acceptance set satisfying it.
                    for accepting in range(1 << size):
                        if carriers & ~accepting:
                            continue
                        terminal_acceptance_checks += 1
                        bad_terminal_acceptance += not (
                            frontier & accepting
                        )

    return {
        "schedules": schedule_count,
        "reached_states": reached_state_count,
        "terminal_acceptance_checks": terminal_acceptance_checks,
        "nonfunctional_reachable_states": nonfunctional_reachable,
        "bad_initial_states": bad_initial_states,
        "empty_reachable_sets": empty_reachable_sets,
        "lost_carrier_states": lost_carrier_states,
        "bad_terminal_acceptance": bad_terminal_acceptance,
    }


def claim8_missing_expansion_countermodel() -> None:
    """The three-record countermodel to the original written obligations."""

    # Records: a=0, b=1, c=2.  Raw u0 extends to complete u1.
    a, b, c = 0, 1, 2
    init = (1 << a) | (1 << b)
    alpha_u0 = a
    alpha_u1 = c
    step = 1 << (a * 3 + c)  # a -> c; b has no successor.
    accepting = 1 << c

    carrier_u0 = (1 << a) | (1 << b)
    retained = 1 << b

    s1 = bool(init & (1 << alpha_u0))
    s2 = bool(step >> (alpha_u0 * 3 + alpha_u1) & 1)
    s3 = bool(accepting & (1 << alpha_u1))
    prune_pm = bool(init & carrier_u0) and bool(retained & carrier_u0)
    unpruned_language_nonempty = bool(image(init, step, 3) & accepting)
    pruned_language_nonempty = bool(image(retained, step, 3) & accepting)
    repaired_expansion = expansion_closed(
        retained,
        carrier_u0,
        image(retained, step, 3),
        1 << c,
        step,
        3,
    )

    check(s1 and s2 and s3, "countermodel satisfies Theorem 8.1 S1--S3")
    check(prune_pm, "countermodel satisfies the written carrier-preservation PM")
    check(unpruned_language_nonempty, "countermodel unpruned language is nonempty")
    check(not pruned_language_nonempty, "countermodel pruned language is empty")
    check(
        not repaired_expansion,
        "countermodel is rejected by program-point expansion closure",
    )


def evaluate_trace(
    size: int,
    initial_frontier: int,
    initial_carriers: int,
    steps: tuple[dict[str, Union[int, str]], ...],
    accepting: int,
) -> dict[str, Union[bool, int]]:
    """Evaluate the four obligations on one explicit finite program trace.

    The trace follows one fixed live raw object.  Expansion frontiers must be
    the exact image of the preceding frontier; prune frontiers must be retained
    subsets.  These are transition semantics, not any of the four theorem
    obligations, and are checked separately as ``reachable``.
    """

    bound = 1 << size
    frontier = initial_frontier
    carriers = initial_carriers
    reachable = (
        0 <= frontier < bound
        and 0 <= carriers < bound
        and 0 <= accepting < bound
    )
    initialization = bool(frontier & carriers)
    expansion = True
    prune = True
    nonfunctional = bin(carriers).count("1") > 1

    for step in steps:
        operation = step["operation"]
        next_frontier = int(step["frontier"])
        next_carriers = int(step["carriers"])
        reachable = (
            reachable
            and 0 <= next_frontier < bound
            and 0 <= next_carriers < bound
        )

        if operation == "E":
            edges = int(step["edges"])
            reachable = (
                reachable
                and 0 <= edges < (1 << (size * size))
                and next_frontier == image(frontier, edges, size)
            )
            expansion = expansion and expansion_closed(
                frontier,
                carriers,
                next_frontier,
                next_carriers,
                edges,
                size,
            )
        elif operation == "P":
            reachable = reachable and not (next_frontier & ~frontier)
            prune = prune and (
                not (frontier & carriers)
                or bool(next_frontier & next_carriers)
            )
        else:
            reachable = False

        frontier = next_frontier
        carriers = next_carriers
        nonfunctional = (
            nonfunctional or bin(carriers).count("1") > 1
        )

    terminal_acceptance = not bool(carriers & ~accepting)
    accepted_reachable = bool(frontier & accepting)
    return {
        "initialization": initialization,
        "expansion closure": expansion,
        "prune preservation": prune,
        "terminal acceptance": terminal_acceptance,
        "reachable": reachable,
        "accepted reachable": accepted_reachable,
        "nonfunctional": nonfunctional,
        "steps": len(steps),
    }


def obligation_mutation_regressions() -> dict[str, int]:
    """Exhibit a reachable false zero after removing each obligation.

    Every entry supplies literal finite frontiers, carrier fibres, expansion
    edges, prune-retained subsets, and an acceptance set.  The named obligation
    fails, the other three hold, the trace is reachable under the transition
    semantics, and its terminal frontier contains no accepted record.
    """

    mutations = (
        # Reachable records advance from a to b, but the fixed live raw object
        # has no declared carrier at either point.
        (
            "initialization",
            evaluate_trace(
                size=2,
                initial_frontier=0b01,
                initial_carriers=0b00,
                steps=(
                    {
                        "operation": "E",
                        "edges": 1 << (0 * 2 + 1),
                        "frontier": 0b10,
                        "carriers": 0b00,
                    },
                    {
                        "operation": "P",
                        "frontier": 0b10,
                        "carriers": 0b00,
                    },
                ),
                accepting=0b00,
            ),
        ),
        # A no-op prune preserves the non-functional fibre {a,b}.  Both
        # reachable carriers expand to c, but c is not a declared next carrier.
        (
            "expansion closure",
            evaluate_trace(
                size=3,
                initial_frontier=0b011,
                initial_carriers=0b011,
                steps=(
                    {
                        "operation": "P",
                        "frontier": 0b011,
                        "carriers": 0b011,
                    },
                    {
                        "operation": "E",
                        "edges": (
                            (1 << (0 * 3 + 2))
                            | (1 << (1 * 3 + 2))
                        ),
                        "frontier": 0b100,
                        "carriers": 0b011,
                    },
                ),
                accepting=0b011,
            ),
        ),
        # Two reachable carriers expand to the non-functional fibre {c,d}.
        # The prune retains d while the declared post-site fibre contains c.
        (
            "prune preservation",
            evaluate_trace(
                size=4,
                initial_frontier=0b0011,
                initial_carriers=0b0011,
                steps=(
                    {
                        "operation": "E",
                        "edges": (
                            (1 << (0 * 4 + 2))
                            | (1 << (1 * 4 + 3))
                        ),
                        "frontier": 0b1100,
                        "carriers": 0b1100,
                    },
                    {
                        "operation": "P",
                        "frontier": 0b1000,
                        "carriers": 0b0100,
                    },
                ),
                accepting=0b0100,
            ),
        ),
        # The prune and expansion preserve a carrier from b to c, but no
        # terminal record is accepted.
        (
            "terminal acceptance",
            evaluate_trace(
                size=3,
                initial_frontier=0b011,
                initial_carriers=0b011,
                steps=(
                    {
                        "operation": "P",
                        "frontier": 0b010,
                        "carriers": 0b110,
                    },
                    {
                        "operation": "E",
                        "edges": 1 << (1 * 3 + 2),
                        "frontier": 0b100,
                        "carriers": 0b100,
                    },
                ),
                accepting=0b000,
            ),
        ),
    )

    obligation_names = (
        "initialization",
        "expansion closure",
        "prune preservation",
        "terminal acceptance",
    )
    verified_countermodels = 0
    reachable_steps = 0
    nonfunctional_countermodels = 0

    for dropped, witness in mutations:
        other_obligations_hold = all(
            bool(witness[name])
            for name in obligation_names
            if name != dropped
        )
        countermodel_verified = (
            bool(witness["reachable"])
            and not bool(witness[dropped])
            and other_obligations_hold
            and not bool(witness["accepted reachable"])
        )
        print(
            f"  drop {dropped}: "
            f"I={int(bool(witness['initialization']))} "
            f"E={int(bool(witness['expansion closure']))} "
            f"P={int(bool(witness['prune preservation']))} "
            f"A={int(bool(witness['terminal acceptance']))} "
            f"accepted={int(bool(witness['accepted reachable']))}"
        )
        check(
            countermodel_verified,
            f"dropping {dropped} admits a reachable finite false-zero "
            "countermodel while the other three obligations hold",
        )
        verified_countermodels += int(countermodel_verified)
        reachable_steps += int(witness["steps"])
        nonfunctional_countermodels += int(bool(witness["nonfunctional"]))

    # Positive non-functional relation: two initial carriers, pruning changes
    # which one survives, expansion from the survivor reaches an accepting
    # terminal carrier.
    initial_frontier = 0b011
    initial_carriers = 0b011
    retained = 0b010
    terminal_carriers = 0b100
    edges = 1 << (1 * 3 + 2)
    expanded = image(retained, edges, 3)
    accepting = 0b100
    check(
        bool(initial_frontier & initial_carriers)
        and bool(retained & initial_carriers)
        and expansion_closed(
            retained,
            initial_carriers,
            expanded,
            terminal_carriers,
            edges,
            3,
        )
        and bool(expanded & terminal_carriers & accepting),
        "non-functional carrier relation composes existentially when every "
        "program-point obligation is present",
    )
    return {
        "countermodels": len(mutations),
        "verified_countermodels": verified_countermodels,
        "countermodel_steps": reachable_steps,
        "nonfunctional_countermodels": nonfunctional_countermodels,
    }


def main() -> int:
    print("original Claim 8: missing program-point expansion axiom")
    claim8_missing_expansion_countermodel()

    print("\nrepaired theorem: exhaustive finite program-point regression")
    summary = exhaustive_program_point_regression()
    for key, value in summary.items():
        print(f"  {key}: {value}")
    check(
        summary["bad_initial_states"] == 0,
        "every enumerated initial model contains a carrier",
    )
    check(
        summary["empty_reachable_sets"] == 0,
        "every obligation-satisfying local step has a reachable model",
    )
    check(
        summary["lost_carrier_states"] == 0,
        "all 189 short schedules preserve a carrier at every program point",
    )
    check(
        summary["bad_terminal_acceptance"] == 0,
        "terminal carrier completeness forces an accepted reachable record",
    )
    check(
        summary["nonfunctional_reachable_states"] > 0,
        "exhaustion includes reachable non-functional carrier relations",
    )

    print("\nmutation sensitivity and a non-functional positive model")
    mutation_summary = obligation_mutation_regressions()
    for key, value in mutation_summary.items():
        print(f"  {key}: {value}")

    print("\nscope boundary")
    check(
        True,
        "finite enumeration corroborates the elementary conditional induction; "
        "it certifies no production prune",
    )

    print()
    if FAILURES:
        print(f"{len(FAILURES)} FAILURES")
        for failure in FAILURES:
            print(f"  - {failure}")
        return 1
    print(
        "prune program-point simulation regressions passed; production "
        "SUB/INV/BND/direct certificates remain a separate open obligation."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
