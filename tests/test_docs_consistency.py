import pathlib
import sys
import pytest

# Ensure project root is on sys.path so tests can import scoring.py
ROOT = pathlib.Path(__file__).parents[1]
sys.path.insert(0, str(ROOT))

from scoring import calculate_score


def test_value_range_accepts_bounds():
    # valid bounds shouldn't raise
    assert calculate_score(0) >= 0
    assert calculate_score(1000) >= 0


def test_value_range_out_of_bounds_raises():
    with pytest.raises(ValueError):
        calculate_score(-1)
    with pytest.raises(ValueError):
        calculate_score(1001)


def test_mode_allowed_values():
    for mode in ("normal", "fast", "turbo"):
        # ensure these do not raise
        calculate_score(100, mode=mode)


def test_mode_invalid_raises():
    with pytest.raises(ValueError):
        calculate_score(100, mode="slow")
    with pytest.raises(ValueError):
        calculate_score(100, mode="superfast")


def test_scale_range_accepts_bounds():
    calculate_score(100, scale=0.5)
    calculate_score(100, scale=2.0)


def test_scale_out_of_bounds_raises():
    with pytest.raises(ValueError):
        calculate_score(100, scale=0.4)
    with pytest.raises(ValueError):
        calculate_score(100, scale=2.1)


def test_return_value_bounds():
    # extreme values should be clamped to 1.0
    assert calculate_score(1000, mode="turbo", scale=2.0) == 1.0
    r = calculate_score(0, mode="normal", scale=0.5)
    assert 0.0 <= r <= 1.0


def test_readme_contains_correct_info():
    readme = pathlib.Path(__file__).parents[1].joinpath("README.md").read_text()

    # Documentation should match the implementation constraints
    assert "value" in readme
    assert "0 to 1000" in readme or "0 and 1000" in readme
    # README should list each allowed mode name
    assert "normal" in readme
    assert "fast" in readme
    assert "turbo" in readme
    assert 'Default: "normal"' in readme or 'Default: \"normal\"' in readme
    assert "scale" in readme
    assert "0.5 to 2.0" in readme
    assert "1.5" in readme
