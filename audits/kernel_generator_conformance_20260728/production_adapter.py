#!/usr/bin/env python3
"""Thin adapter around the frozen production generator snapshot."""
from __future__ import annotations

import ast
import importlib
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
SNAPSHOT = HERE / "production_snapshot"
sys.path.insert(0, str(SNAPSHOT))


def _compat_popcount(value: int) -> int:
    return bin(value).count("1")


class _BitCountCompat(ast.NodeTransformer):
    """Map zero-argument ``x.bit_count()`` to the portable helper."""

    def visit_Call(self, node):
        node = self.generic_visit(node)
        if (
            isinstance(node.func, ast.Attribute)
            and node.func.attr == "bit_count"
            and not node.args
            and not node.keywords
        ):
            return ast.copy_location(
                ast.Call(
                    func=ast.Name(
                        id="_compat_popcount", ctx=ast.Load()
                    ),
                    args=[node.func.value],
                    keywords=[],
                ),
                node,
            )
        return node


class _GeneralBaseCompat(ast.NodeTransformer):
    """Inject the already compatibility-loaded frozen base module."""

    def visit_Assign(self, node):
        node = self.generic_visit(node)
        if (
            len(node.targets) == 1
            and isinstance(node.targets[0], ast.Name)
            and node.targets[0].id == "base"
            and isinstance(node.value, ast.Call)
            and isinstance(node.value.func, ast.Name)
            and node.value.func.id == "_load_base"
            and not node.value.args
            and not node.value.keywords
        ):
            node.value = ast.copy_location(
                ast.Name(id="_compat_base", ctx=ast.Load()),
                node.value,
            )
        return node


def _load_transformed(
    name: str,
    path: Path,
    *,
    compat_base=None,
):
    tree = ast.parse(path.read_text(), filename=str(path))
    tree = _BitCountCompat().visit(tree)
    if compat_base is not None:
        tree = _GeneralBaseCompat().visit(tree)
    ast.fix_missing_locations(tree)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    module._compat_popcount = _compat_popcount
    if compat_base is not None:
        module._compat_base = compat_base
    sys.modules[name] = module
    exec(compile(tree, str(path), "exec"), module.__dict__)
    return module


if sys.version_info >= (3, 10):
    # Modern interpreters execute the cited, byte-identical snapshots directly.
    production = importlib.import_module("general_kernel_generator")
else:
    # Python 3.9 lacks int.bit_count(). Transform only those zero-argument
    # calls in memory; files and source hashes remain byte-identical. The
    # general module receives the likewise transformed frozen base module.
    frozen_base = _load_transformed(
        "_kernel_conformance_frozen_base_py39",
        SNAPSHOT / "six_clean_tie_certificates.py",
    )
    production = _load_transformed(
        "_kernel_conformance_frozen_generator_py39",
        SNAPSHOT / "general_kernel_generator.py",
        compat_base=frozen_base,
    )


def design_payload() -> dict:
    return {
        "loop_classes": [list(x) for x in production.LOOP_CLASSES],
        "flag_pairs": [list(x) for x in production.FLAG_PAIR],
    }


def enumerate_stratum(
    *,
    loop_universe: tuple[int, ...],
    target_loops: int,
    beta: int,
    delta: int,
    max_deficiency: int = 4,
    required_loop_ids: tuple[int, ...] = (),
    required_incidences: tuple[tuple[int, int], ...] = (),
    forbidden_class_ids: tuple[int, ...] = (),
    forbidden_loop_ids: tuple[int, ...] = (),
    canonical_root: bool = True,
    fixed_root_loop: int | None = None,
) -> set[int]:
    bounds = None
    if max_deficiency < 4:
        bounds = {
            loop_id: (0, max_deficiency) for loop_id in loop_universe
        }
    spec = production.GeneratorSpec(
        target_loops=target_loops,
        target_beta=beta,
        target_delta=delta,
        required_loop_ids=required_loop_ids,
        required_incidences=required_incidences,
        forbidden_class_mask=sum(1 << c for c in forbidden_class_ids),
        forbidden_loop_mask=sum(1 << l for l in forbidden_loop_ids),
        allowed_loop_mask=sum(1 << l for l in loop_universe),
        loop_deficiency_bounds=bounds,
        canonical_root=canonical_root,
        fixed_root_loop=fixed_root_loop,
    )
    return {row.edge_mask for row in production.enumerate_kernels(spec)}
