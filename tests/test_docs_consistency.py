import re
from pathlib import Path

import pytest

from scoring import calculate_score

ROOT = Path(__file__).resolve().parents[1]
README_TEXT = (ROOT / "README.md").read_text()
CODE_TEXT = (ROOT / "scoring.py").read_text()


def extract_defaults(code: str):
    m = re.search(
        r'def\s+calculate_score\(value:\s*int,\s*mode:\s*str\s*=\s*"([^"]+)",\s*scale:\s*float\s*=\s*([0-9.]+)\)',
        code,
    )
    assert m, "Could not parse defaults from scoring.py"
    return m.group(1), float(m.group(2))


def extract_value_max(code: str) -> int:
    m = re.search(r'0\s*<=\s*value\s*<=\s*(\d+)', code)
    assert m, "Could not parse value max bound from scoring.py"
    return int(m.group(1))


def extract_scale_bounds(code: str):
    m = re.search(r'([0-9.]+)\s*<=\s*scale\s*<=\s*([0-9.]+)', code)
    assert m, "Could not parse scale bounds from scoring.py"
    return float(m.group(1)), float(m.group(2))


def extract_modes(code: str):
    m = re.search(r'mode\s+not\s+in\s+\(([^)]+)\)', code)
    assert m, "Could not find mode validation in scoring.py"
    modes = [token.strip().strip('"').strip("'") for token in m.group(1).split(",")]
    return set(modes)


def _line_starting_with(prefix: str):
    for line in README_TEXT.splitlines():
        if line.strip().startswith(prefix):
            return line
    raise AssertionError(f"Could not find line starting with: {prefix}")


def get_doc_modes() -> set:
    mode_line = _line_starting_with("- **mode**")
    return set(re.findall(r'"([^\"]+)"', mode_line))


def test_readme_matches_code_constraints():
    mode_default, scale_default = extract_defaults(CODE_TEXT)
    value_max = extract_value_max(CODE_TEXT)
    scale_min, scale_max = extract_scale_bounds(CODE_TEXT)
    expected_modes = extract_modes(CODE_TEXT)

    # value range in README
    assert re.search(rf"Must be between \*\*0 and {value_max}\*\*", README_TEXT)

    # default mode mentioned
    assert f'"{mode_default}"' in README_TEXT

    # mode listing matches exactly
    doc_modes = get_doc_modes()
    assert doc_modes == expected_modes

    # scale default & range
    assert re.search(rf"Defaults to \*\*{scale_default}\*\*", README_TEXT)
    assert re.search(rf"range \*\*{scale_min} to {scale_max}\*\*", README_TEXT)


def test_value_range_enforced():
    calculate_score(0)
    calculate_score(1000)
    with pytest.raises(ValueError):
        calculate_score(-1)
    with pytest.raises(ValueError):
        calculate_score(1001)


def test_scale_range_enforced():
    calculate_score(100, scale=0.5)
    calculate_score(100, scale=2.0)
    with pytest.raises(ValueError):
        calculate_score(100, scale=0.49)
    with pytest.raises(ValueError):
        calculate_score(100, scale=2.1)


@pytest.mark.parametrize(
    "mode,value,scale,expected",
    [
        ("normal", 500, 1.5, 0.75),
        ("fast", 500, 1.0, 0.6),
        ("turbo", 900, 2.0, 1.0),
    ],
)
def test_examples_and_behavior(mode, value, scale, expected):
    assert calculate_score(value, mode=mode, scale=scale) == pytest.approx(expected)


def test_modes_enforced():
    for mode in ["normal", "fast", "turbo"]:
        calculate_score(100, mode=mode)
    with pytest.raises(ValueError):
        calculate_score(100, mode="slow")


def test_output_capped_at_one():
    assert calculate_score(1000, mode="turbo", scale=2.0) <= 1.0
    assert calculate_score(1000, mode="turbo", scale=2.0) == 1.0
