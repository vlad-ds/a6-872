#!/usr/bin/env python3
"""Shared explicit verification checks for the a7_5896 v2 bundle."""
from __future__ import annotations

import sys

MIN_PYTHON = (3, 10)
TESTED_PYTHON = "3.12.12"

if sys.version_info < MIN_PYTHON:
    raise SystemExit(
        f"ERROR: Python {MIN_PYTHON[0]}.{MIN_PYTHON[1]}+ is required; "
        f"found {sys.version.split()[0]}"
    )
if not __debug__:
    raise SystemExit(
        "ERROR: optimized Python execution is forbidden for this proof bundle; "
        "unset PYTHONOPTIMIZE and do not use python -O/-OO"
    )


class VerificationError(RuntimeError):
    """Raised when a certificate or replay condition fails."""


def require(condition: object, message: str) -> None:
    """Fail explicitly when a load-bearing verification condition is false."""
    if not condition:
        raise VerificationError(message)
