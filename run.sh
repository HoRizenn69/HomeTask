#!/bin/sh
set -e
cd "$(dirname "$0")"

if command -v py >/dev/null 2>&1; then
  PY=py
elif command -v python >/dev/null 2>&1; then
  PY=python
else
  echo "Python not found (tried py, python)." >&2
  exit 127
fi

if [ "$#" -eq 0 ]; then
  "$PY" -m pytest tests -q
  exit 0
fi

if [ "$#" -lt 2 ]; then
  echo "Usage: ./run.sh output.xml input.cfg" >&2
  echo "Use forward slashes: ./run.sh out.xml examples/server.cfg" >&2
  exit 2
fi

out="$1"
in="$2"
mkdir -p "$(dirname "$out")"
"$PY" -m src.main -o "$out" < "$in"