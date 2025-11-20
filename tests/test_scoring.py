import pytest
from scoring import calculate_score


def test_default_behavior():
    # default mode="normal", default scale=1.5
    assert calculate_score(500) == pytest.approx(0.75)


def test_value_bounds_valid():
    # edge values should be valid
    assert calculate_score(0) == pytest.approx(0.0)
    assert calculate_score(1000) == pytest.approx(1.0)  # base=1.0 * scale 1.5 -> min(1.5,1.0) = 1.0


def test_value_bounds_invalid():
    with pytest.raises(ValueError):
        calculate_score(-1)
    with pytest.raises(ValueError):
        calculate_score(1001)


def test_modes():
    # normal mode
    assert calculate_score(200, mode="normal", scale=1.0) == pytest.approx(0.2)
    # fast mode multiplies by 1.2
    assert calculate_score(200, mode="fast", scale=1.0) == pytest.approx(0.2 * 1.2)
    # turbo mode multiplies by 1.5
    assert calculate_score(200, mode="turbo", scale=1.0) == pytest.approx(0.2 * 1.5)
    # invalid mode should raise
    with pytest.raises(ValueError):
        calculate_score(100, mode="slow")


def test_scale_range_valid_invalid():
    # valid scales
    assert calculate_score(200, scale=0.5) == pytest.approx(0.2 * 0.5)
    assert calculate_score(200, scale=2.0) == pytest.approx(min(0.2 * 2.0, 1.0))
    # invalid scales
    with pytest.raises(ValueError):
        calculate_score(200, scale=0.49)
    with pytest.raises(ValueError):
        calculate_score(200, scale=2.01)


def test_example_case_matches_expected():
    # Example from README: example uses valid values
    res = calculate_score(value=100, mode="fast", scale=1.0)
    expected = (100 / 1000) * 1.2 * 1.0
    assert res == pytest.approx(expected)
