#!/usr/bin/env bash
# PRD-INC-302 harness (Ubuntu) - thin wrapper over common/lab_engine.py
set -u
LAB_DIR="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"
if [ ! -f "$LAB_DIR/engine/lab-common.sh" ]; then
    echo "ERROR: the 'common' folder was not found inside this scenario folder."
    echo "Keep the scenario folder exactly as received (it must contain the engine folder)."
    echo "Expected: $LAB_DIR/engine/lab-common.sh"
    exit 2
fi
. "$LAB_DIR/engine/lab-common.sh"

case "${1:-help}" in
    start|check|reset) run_engine D3-2 "$1"; exit $? ;;
    *) echo "Usage: ./lab.sh [start|check|reset|help]" ;;
esac
