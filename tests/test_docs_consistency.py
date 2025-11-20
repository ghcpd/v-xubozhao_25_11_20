import re
import os
import pytest

from scoring import calculate_score


def read_readme():
    root = os.path.dirname(os.path.dirname(__file__))
    path = os.path.join(root, "README.md")
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def test_readme_contains_normal_fast_turbo_modes():
    txt = read_readme()
    assert "normal" in txt and "fast" in txt and "turbo" in txt


def test_readme_default_scale_and_ranges():
    txt = read_readme()
    # default scale 1.5
    assert "Defaults to **1.5**" in txt or "Defaults to 1.5" in txt
    # value range 0 to 1000
    assert "0 and 1000" in txt or "0 to 1000" in txt
    # scale range 0.5 to 2.0
    assert "0.5 to 2.0" in txt


def test_examples_from_readme_match_implementation():
    # Example 1: default behavior
    result_default = calculate_score(value=500)
    assert pytest.approx(result_default, rel=1e-9) == 0.75

    # Example 2: fast mode with custom scale
    result_fast = calculate_score(value=100, mode="fast", scale=1.0)
    assert pytest.approx(result_fast, rel=1e-9) == 0.12


def test_value_bounds_errors():
    with pytest.raises(ValueError):
        calculate_score(-1)
    with pytest.raises(ValueError):
        calculate_score(1001)


def test_mode_validation_error():
    with pytest.raises(ValueError):
        calculate_score(10, mode="slow")


def test_scale_bounds_validation():
    with pytest.raises(ValueError):
        calculate_score(10, scale=0.0)
    with pytest.raises(ValueError):
        calculate_score(10, scale=2.1)


def test_accepts_float_value_and_int_scale():
    # code allows float inputs for value and int scalars for scale
    res = calculate_score(500.5, mode="normal", scale=1)
    assert 0 <= res <= 1


def test_return_range_for_various_inputs():
    assert 0 <= calculate_score(0) <= 1
    assert 0 <= calculate_score(1000) <= 1
    assert 0 <= calculate_score(1000, mode="turbo", scale=2.0) <= 1
import re


def test_readme_contains_correct_ranges_and_defaults():
    with open("README.md", "r", encoding="utf-8") as f:
        content = f.read()

    # Check value range
    assert "0 and 1000" in content or "0 to 1000" in content

    # Check modes
    assert "\"normal\"" in content
    assert "\"fast\"" in content
    assert "\"turbo\"" in content
    # README should not claim a "slow" mode exists
    assert "\"slow\"" not in content

    # Check default mode
    assert (
        "Default: \"normal\"" in content
        or "Default: \"normal\"." in content
        or "Default: `\"normal\"`" in content
        or "Default: `\"normal\"`." in content
        or "Default: `\"normal\"`" in content
    )

    # Check scale default and range
    assert "Defaults to **1.5**" in content or "Defaults to **1.5**." in content or "Defaults to 1.5" in content
    assert "0.5 to 2.0" in content or "0.5 to 2.0" in content


def test_readme_parameter_type_annotations_match_implementation():
    # README should document types consistent with the function's signature
    with open("README.md", "r", encoding="utf-8") as f:
        content = f.read()

    # The code annotates `value` as int, and `scale` as float
        # The code annotates `value` as int, but the implementation accepts floats too
        # README should document `value` as int or float
        assert "**value** (int or float)" in content or "**value** (int," in content or "**value** (float" in content
    assert "**scale** (float" in content
