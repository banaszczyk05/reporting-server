#!/bin/sh
set -eu
ROOT="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
cd "$ROOT"

if [ -s "$ROOT/program" ] && [ -x "$ROOT/program" ]; then
    "$ROOT/program"
else
    python3 "$ROOT/program.py"
fi
python3 "$ROOT/raport.py"
