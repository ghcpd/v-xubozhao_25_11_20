#!/usr/bin/env bash
set -euo pipefail

# Create a virtual environment and install test dependencies.
python -m venv .venv
if [ -f .venv/bin/activate ]; then
  # POSIX
  source .venv/bin/activate
fi
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

echo "Setup complete. Activate virtualenv with: source .venv/bin/activate"
#!/usr/bin/env bash
set -euo pipefail

# Creates a venv and installs dependencies from requirements.txt
python -m venv .venv
.
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt

echo "Setup complete. Activate the venv with:"
echo "  - POSIX: source .venv/bin/activate"
echo "  - PowerShell: .\.venv\Scripts\Activate.ps1"
