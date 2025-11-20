#!/usr/bin/env bash
set -euo pipefail

# Activate venv if present
if [ -f .venv/bin/activate ]; then
  source .venv/bin/activate
fi

echo "Running tests..."
pytest -q

echo "All tests passed."