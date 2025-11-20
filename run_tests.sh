#!/usr/bin/env bash
set -euo pipefail
echo "Running tests..."
if [ -f ".venv/Scripts/activate" ]; then
  source .venv/Scripts/activate
else
  source .venv/bin/activate
fi
pytest -q
