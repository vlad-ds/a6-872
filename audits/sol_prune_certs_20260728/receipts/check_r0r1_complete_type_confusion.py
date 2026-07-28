#!/usr/bin/env python3
"""Negative control for the generic R0/R1 sidecar completeness gate.

The test universe is independently specified: an empty candidate stream and two
sidecars differing only in the JSON type of ``complete``.  JSON boolean false
must not authorize UNSAT; neither may the string "false".
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import sys
import tempfile
import types

PIPELINE = Path(
    "/Volumes/TOSHIBA/superperm_a6_872_handoff_20260728/"
    "superperm_n6/pro/r0r1/superperm_certificate_pipeline"
)
sys.path.insert(0, str(PIPELINE))

# The independently specified stream is empty, so no design primitive is read.
# Stub the heavyweight adapter module to keep this gate-level negative control
# runnable on the campaign's stock Python 3.9 without altering production code.
known_stub = types.ModuleType("r0_r1_known_adapters")
known_stub.DESIGN = None
sys.modules["r0_r1_known_adapters"] = known_stub

from plugin_api import RunContext  # noqa: E402
from r0_r1_plugin import run_cell  # noqa: E402


CELL = {
    "id": "negative_control_cell",
    "beta_values": [0],
}


def run_case(complete_value: object) -> dict[str, object]:
    with tempfile.TemporaryDirectory(prefix="r0r1-complete-type-") as tmp:
        root = Path(tmp)
        inputs = root / "r0_inputs"
        inputs.mkdir()
        (inputs / "negative_control_cell.jsonl").write_text("", encoding="utf-8")
        (inputs / "negative_control_cell.meta.json").write_text(
            json.dumps(
                {
                    "cell_id": "negative_control_cell",
                    "complete": complete_value,
                    "candidate_count": 0,
                    "generator": "independent-empty-negative-control",
                },
                sort_keys=True,
            )
            + "\n",
            encoding="utf-8",
        )
        context = RunContext(
            package_dir=str(PIPELINE),
            output_dir=str(root),
            cache_dir=str(root / "cache"),
            workers=1,
        )
        return dict(run_cell(CELL, context))


def main() -> None:
    os.environ.pop("SUPERPERM_R0_INPUT_DIR", None)
    os.environ.pop("SUPERPERM_R0_PROVIDER", None)

    boolean_false = run_case(False)
    string_false = run_case("false")
    result = {
        "boolean_false_input_complete": boolean_false["input_complete"],
        "boolean_false_verdict": boolean_false["verdict"],
        "defect": (
            "string complete='false' is coerced with bool(value) and authorizes UNSAT"
        ),
        "status": "DEFECT_CONFIRMED",
        "string_false_input_complete": string_false["input_complete"],
        "string_false_verdict": string_false["verdict"],
    }

    expected = {
        "boolean_false_input_complete": False,
        "boolean_false_verdict": "UNKNOWN",
        "defect": (
            "string complete='false' is coerced with bool(value) and authorizes UNSAT"
        ),
        "status": "DEFECT_CONFIRMED",
        "string_false_input_complete": True,
        "string_false_verdict": "UNSAT",
    }
    if result != expected:
        raise AssertionError((result, expected))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
