#!/usr/bin/env bash
set -euo pipefail

python -m venv .venv

if [ -f ".venv/bin/activate" ]; then
  # POSIX
  . .venv/bin/activate
elif [ -f ".venv/Scripts/activate" ]; then
  # Windows Git Bash / Cygwin
  . .venv/Scripts/activate
else
  echo "Could not find venv activate script" >&2
  exit 1
fi

python -m pip install --upgrade pip
python -m pip install -r requirements.txt
