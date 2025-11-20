#!/usr/bin/env bash
set -euo pipefail

# Ensure the project's root is first on PYTHONPATH so local modules are preferred over site-packages
export PYTHONPATH="$(pwd)":${PYTHONPATH:-}

.venv/bin/python -m pytest -q
#!/usr/bin/env bash
set -euo pipefail

pytest -q
#!/usr/bin/env bash
set -euo pipefail

# Activates the local venv (if present) and runs pytest
if [ -f .venv/bin/activate ]; then
  source .venv/bin/activate
fi

pytest -q
