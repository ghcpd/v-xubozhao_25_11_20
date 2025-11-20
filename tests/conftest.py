import os
import sys

# Ensure the project's root is first on sys.path so the local `scoring` module
# gets imported instead of any `scoring` package installed in site-packages.
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
