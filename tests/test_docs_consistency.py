from pathlib import Path
import sys

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
README = PROJECT_ROOT / "README.md"
sys.path.insert(0, str(PROJECT_ROOT))


def _readme_text() -> str:
    return README.read_text(encoding="utf-8")


def test_readme_value_range_mentions_correct_bounds():
    text = _readme_text()
    assert "**value** (int): Must be between **0 and 1000**." in text


def test_readme_mode_mentions_defaults_and_options():
    text = _readme_text()
    assert 'Accepts "normal", "fast", or "turbo".' in text
    assert 'Default: "normal"' in text


def test_readme_scale_mentions_defaults_and_range():
    text = _readme_text()
    assert 'Defaults to **1.5**.' in text
    assert 'range **0.5 to 2.0**' in text


def test_value_constraints_enforced():
    from scoring import calculate_score

    assert calculate_score(0, mode="normal", scale=0.5) == 0
    assert calculate_score(1000, mode="normal", scale=2.0) == 1.0
    with pytest.raises(ValueError):
        calculate_score(-1)
    with pytest.raises(ValueError):
        calculate_score(1001)


def test_mode_constraints_enforced():
    from scoring import calculate_score

    assert calculate_score(100, mode="normal", scale=1.0) > 0
    assert calculate_score(100, mode="fast", scale=1.0) > 0
    assert calculate_score(100, mode="turbo", scale=1.0) > 0
    with pytest.raises(ValueError):
        calculate_score(100, mode="slow", scale=1.0)


def test_scale_constraints_enforced():
    from scoring import calculate_score

    assert calculate_score(100, mode="normal", scale=0.5) > 0
    assert calculate_score(100, mode="normal", scale=2.0) <= 1.0
    for invalid in (0.4, 2.1):
        with pytest.raises(ValueError):
            calculate_score(100, mode="normal", scale=invalid)
