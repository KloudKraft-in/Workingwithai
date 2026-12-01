#!/usr/bin/env bash
# lab-common.sh - shared by every scenario's lab.sh (Ubuntu / Linux / macOS)
COMMON_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

find_python() {
    for p in python3 python; do
        if command -v "$p" >/dev/null 2>&1 && "$p" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)' 2>/dev/null; then
            echo "$p"; return 0
        fi
    done
    return 1
}

run_engine() {   # run_engine <ID like D1-1> <start|check|reset>
    local PY
    PY="$(find_python)" || { echo "Python 3.10+ was not found. Run: ./setup/setup_ubuntu.sh"; return 3; }
    "$PY" "$COMMON_DIR/lab_engine.py" "$1" "$2"
}
