import sys
import os
import pytest

# Ensure the project root is on sys.path so that tests can import scoring.py
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir)))

from scoring import calculate_score
import re


def test_value_range_enforced():
    with pytest.raises(ValueError) as exc:
        calculate_score(-1)
    assert "value must be between 0 and 1000" in str(exc.value)

    with pytest.raises(ValueError) as exc:
        calculate_score(1001)
    assert "value must be between 0 and 1000" in str(exc.value)

    # Valid boundary values
    assert 0.0 <= calculate_score(0) <= 1.0
    assert 0.0 <= calculate_score(1000) <= 1.0


def test_mode_allowed_and_default():
    # default mode is 'normal'
    default_result = calculate_score(200)
    normal_result = calculate_score(200, mode="normal")
    assert default_result == normal_result

    # invalid mode
    with pytest.raises(ValueError) as exc:
        calculate_score(100, mode="slow")
    assert "mode must be one of: normal, fast, turbo" in str(exc.value)

    # valid modes
    for m in ("normal", "fast", "turbo"):
        assert 0.0 <= calculate_score(300, mode=m) <= 1.0


def test_scale_allowed_and_default():
    # default scale is 1.5
    default = calculate_score(400)
    explicit = calculate_score(400, scale=1.5)
    assert default == explicit

    # invalid scale values
    with pytest.raises(ValueError):
        calculate_score(100, scale=0.4)
    with pytest.raises(ValueError):
        calculate_score(100, scale=2.1)

    # valid scale bounds
    assert 0.0 <= calculate_score(500, scale=0.5) <= 1.0
    assert 0.0 <= calculate_score(500, scale=2.0) <= 1.0


def test_readme_matches_code():
    text = open("README.md", "r", encoding="utf-8").read()
    assert "0 and 1000" in text or "0 to 1000" in text
    assert "normal" in text and "fast" in text and "turbo" in text
    assert "1.5" in text
    assert "0.5" in text and "2.0" in text
