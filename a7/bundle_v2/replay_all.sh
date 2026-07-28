#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd -P)"
PYTHON="${PYTHON:-python3}"
TESTED_PYTHON="3.12.12"

if [[ -n "${PYTHONOPTIMIZE:-}" ]]; then
  echo "ERROR: PYTHONOPTIMIZE must be unset for proof replay" >&2
  exit 2
fi

PY_VERSION="$($PYTHON -c 'import sys; print(".".join(map(str,sys.version_info[:3])))')"
$PYTHON - <<'PY'
import sys
if sys.version_info < (3, 10):
    raise SystemExit(f"ERROR: Python 3.10+ required; found {sys.version.split()[0]}")
if not __debug__:
    raise SystemExit("ERROR: optimized Python execution is forbidden")
PY
if [[ "$PY_VERSION" != "$TESTED_PYTHON" ]]; then
  if [[ "${ALLOW_UNPINNED_PYTHON:-0}" != "1" ]]; then
    echo "ERROR: deterministic replay is pinned to Python $TESTED_PYTHON; found $PY_VERSION." >&2
    echo "Set ALLOW_UNPINNED_PYTHON=1 only for an explicitly noncanonical portability replay." >&2
    exit 2
  fi
  echo "WARNING: unpinned portability replay on Python $PY_VERSION (canonical pin: $TESTED_PYTHON)" >&2
fi

WORK_INPUT="${1:-replay_work}"
if [[ "$WORK_INPUT" = /* ]]; then
  WORK_CANDIDATE="$WORK_INPUT"
else
  WORK_CANDIDATE="$ROOT/$WORK_INPUT"
fi
WORK="$($PYTHON -c 'import os,sys; print(os.path.realpath(sys.argv[1]))' "$WORK_CANDIDATE")"

# Recursive deletion is permitted only for a dedicated replay_work path inside
# this bundle.  Refuse empty, root, bundle-root, symlink, or arbitrary targets.
case "$WORK" in
  "$ROOT/replay_work"|"$ROOT"/replay_work_*) ;;
  *) echo "ERROR: unsafe work directory '$WORK'; use replay_work or replay_work_* inside '$ROOT'" >&2; exit 2 ;;
esac
if [[ -z "$WORK" || "$WORK" == "/" || "$WORK" == "$ROOT" || -L "$WORK" ]]; then
  echo "ERROR: refusing unsafe recursive deletion target '$WORK'" >&2
  exit 2
fi
rm -rf -- "$WORK"
mkdir -p -- "$WORK"

# Stage immutable source and documentation files into a clean directory.
cp "$ROOT"/*.py "$ROOT"/*.cpp "$ROOT"/README.md "$ROOT"/CHANGELOG.md \
   "$ROOT"/A7_5896_PROOF_NOTE.md "$ROOT"/.python-version "$WORK"/

CXX="${CXX:-c++}"
"$CXX" -O3 -std=c++17 -o "$WORK/a7_macro_chain" "$WORK/a7_macro_chain.cpp"
"$CXX" -O3 -std=c++17 -o "$WORK/a7_mitm_verify" "$WORK/a7_mitm_verify.cpp"

normalize_runtime() {
  sed -E 's/sec=[0-9.eE+-]+/sec=REPLAY/g'
}

"$WORK/a7_macro_chain" 0 10 \
  | normalize_runtime \
  > "$WORK/a7_macro_chain_0_10.log"
"$PYTHON" "$WORK/crosscheck_macro_chain.py" --n 7 --max-budget 10 \
  | sed -E -e 's/sec=[0-9.eE+-]+/sec=REPLAY/g' -e 's/cross-check passed in [0-9.eE+-]+s/cross-check passed in REPLAY/' \
  > "$WORK/a7_macro_chain_0_10_independent.log"

"$PYTHON" "$WORK/run_a7_mitm_tight.py" --binary "$WORK/a7_mitm_verify" \
  > "$WORK/a7_mitm_tight.log"
"$PYTHON" "$WORK/run_a7_m21_mitm.py" --binary "$WORK/a7_mitm_verify" \
  > "$WORK/a7_m21_mitm.log"
"$PYTHON" "$WORK/a7_m21_refine.py" \
  | normalize_runtime \
  > "$WORK/a7_m21_refine.log"
"$PYTHON" "$WORK/a7_mitm_independent_grouped.py" --root "$WORK" --group low \
  | normalize_runtime \
  > "$WORK/a7_mitm_independent_low.log"
"$PYTHON" "$WORK/a7_mitm_independent_grouped.py" --root "$WORK" --group g19 \
  | normalize_runtime \
  > "$WORK/a7_mitm_independent_g19.log"
"$PYTHON" "$WORK/a7_mitm_independent_parallel.py" \
  | normalize_runtime \
  > "$WORK/a7_mitm_independent_parallel.log"

"$PYTHON" "$WORK/verify_a7_lower_levels.py" > "$WORK/verify_a7_lower_levels.log"
"$PYTHON" "$WORK/a7_delta12_frontier.py" --root "$WORK" --output "$WORK/A7_DELTA12_FRONTIER.csv" \
  > "$WORK/a7_delta12_frontier.log"
"$PYTHON" "$WORK/verify_a7_5896.py" > "$WORK/verify_a7_5896.log"
"$PYTHON" "$WORK/crosscheck_a7_5896.py" > "$WORK/crosscheck_a7_5896.log"
"$PYTHON" "$WORK/a7_capacity_refine.py" --root "$WORK" > "$WORK/a7_capacity_refine.log"
"$PYTHON" "$WORK/audit_a7_5896.py" --root "$WORK" > "$WORK/audit_a7_5896.log"

cmp "$ROOT/A7_DELTA12_FRONTIER.csv" "$WORK/A7_DELTA12_FRONTIER.csv"

# Optimized execution must fail before any certificate can be accepted.
if PYTHONOPTIMIZE=1 "$PYTHON" "$WORK/audit_a7_5896.py" --root "$WORK" \
     > "$WORK/optimized_rejection.stdout" 2> "$WORK/optimized_rejection.stderr"; then
  echo "ERROR: optimized audit execution unexpectedly succeeded" >&2
  exit 2
fi
grep -q 'optimized Python execution is forbidden' "$WORK/optimized_rejection.stderr"

cat "$WORK/audit_a7_5896.log"
echo "PASS full clean replay: python=$PY_VERSION work=$WORK"
