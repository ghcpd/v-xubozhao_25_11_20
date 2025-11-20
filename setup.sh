#!/usr/bin/env bash
# Prepare test environment (virtualenv) and install requirements
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt

echo "Setup complete. To run tests: ./run_tests.sh"