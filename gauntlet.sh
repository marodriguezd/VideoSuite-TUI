#!/usr/bin/env bash
# The Gauntlet — the single verification command for VideoSuite TUI.
#
# A change is not done until ./gauntlet.sh is green. CI runs exactly this
# script on every pull request; there is no other verification path.
#
# Steps, in order, failing fast:
#   1. ruff format --check   (formatting)
#   2. ruff check            (lint; any finding fails)
#   3. pytest tests/guardrails/  (house-rule guardrail tests)
#   4. pytest tests/         (the full test suite)
set -euo pipefail

cd "$(dirname "$(realpath "$0")")"

# Use the project virtualenv when present; fall back to the PATH python.
# CI provisions .venv with `uv sync --locked` from uv.lock.
if [[ -x .venv314/bin/python ]]; then
    PY=.venv314/bin/python
elif [[ -x .venv/bin/python ]]; then
    PY=.venv/bin/python
else
    PY=python
fi

# The GUI tests construct real Tk windows and need a display. When there
# is none but xvfb-run is available, run pytest under a virtual one.
PYTEST=("$PY" -m pytest)
if [[ -z "${DISPLAY:-}" ]] && command -v xvfb-run >/dev/null 2>&1; then
    PYTEST=(xvfb-run -a "$PY" -m pytest)
fi

echo "==> [1/4] ruff format --check"
"$PY" -m ruff format --check .

echo "==> [2/4] ruff check"
"$PY" -m ruff check .

echo "==> [3/4] guardrail tests"
"${PYTEST[@]}" tests/guardrails/ -q

echo "==> [4/4] full test suite"
"${PYTEST[@]}" tests/ -q

echo "==> GAUNTLET GREEN"
