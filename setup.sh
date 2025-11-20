#!/usr/bin/env bash
set -euo pipefail

echo "Setting up virtual environment and installing dependencies..."
python -m venv .venv
if [ -f ".venv/Scripts/activate" ]; then
  source .venv/Scripts/activate
else
  source .venv/bin/activate
fi
python -m pip install --upgrade pip
pip install -r requirements.txt
echo "Setup complete. Activate the venv with: source .venv/Scripts/activate (on Windows PowerShell use .\.venv\Scripts\Activate.ps1)"
