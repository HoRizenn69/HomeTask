#!/bin/sh
set -e
cd "$(dirname "$0")"

if [ "$#" -eq 0 ]; then
  python -m pytest tests -q
  exit 0
fi

if [ "$#" -lt 2 ]; then
  echo "Usage: ./run.sh output.xml input.cfg" >&2
  exit 2
fi

python -m src.main -o "$1" < "$2"