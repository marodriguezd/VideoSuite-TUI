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
#
# Every run also writes gauntlet.log (gitignored): one timestamped line
# at the start and end of each phase, so a long run is never a black
# box — a live run's last line is recent, a hung one has stopped.
# CI uploads the log as an artifact, on failure too. The checks, their
# order and the verdict are unchanged; only visibility is added.
set -euo pipefail

cd "$(dirname "$(realpath "$0")")"

LOG_FILE="$PWD/gauntlet.log"
: >"$LOG_FILE"

stamp() { date '+%Y-%m-%d %H:%M:%S'; }

# Phase lines go to the terminal and to the log; step output flows to
# the terminal exactly as before.
phase() { echo "[$(stamp)] ==> $*" | tee -a "$LOG_FILE"; }

run_phase() {
    local n="$1" total="$2" name="$3"
    shift 3
    phase "[$n/$total] $name — start"
    local t0=$SECONDS
    if "$@"; then
        phase "[$n/$total] $name — OK ($((SECONDS - t0))s)"
    else
        local rc=$?
        phase "[$n/$total] $name — FAILED (rc=$rc, $((SECONDS - t0))s)"
        exit "$rc"
    fi
}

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

phase "gauntlet start (python: $PY)"
run_phase 1 4 "ruff format --check" "$PY" -m ruff format --check .
run_phase 2 4 "ruff check" "$PY" -m ruff check .
run_phase 3 4 "guardrail tests" "${PYTEST[@]}" tests/guardrails/ -q
run_phase 4 4 "full test suite" "${PYTEST[@]}" tests/ -q
phase "GAUNTLET GREEN"
