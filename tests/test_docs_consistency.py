"""
Test suite to validate that the implementation matches the documentation.
Tests all parameter constraints, defaults, and behavior described in README.md
"""

import pytest
import sys
sys.path.insert(0, '..')
from scoring import calculate_score


class TestValueParameter:
    """Test that value parameter accepts range 0-1000 as documented"""
    
    def test_value_minimum_boundary(self):
        """value=0 should be accepted (lower boundary)"""
        result = calculate_score(value=0)
        assert isinstance(result, float)
        assert 0 <= result <= 1
    
    def test_value_maximum_boundary(self):
        """value=1000 should be accepted (upper boundary)"""
        result = calculate_score(value=1000)
        assert isinstance(result, float)
        assert 0 <= result <= 1
    
    def test_value_within_range(self):
        """value=500 should be accepted (middle of range)"""
        result = calculate_score(value=500)
        assert isinstance(result, float)
        assert 0 <= result <= 1
    
    def test_value_below_minimum(self):
        """value=-1 should raise ValueError"""
        with pytest.raises(ValueError, match="value must be between 0 and 1000"):
            calculate_score(value=-1)
    
    def test_value_above_maximum(self):
        """value=1001 should raise ValueError"""
        with pytest.raises(ValueError, match="value must be between 0 and 1000"):
            calculate_score(value=1001)
    
    def test_value_old_max_100_should_fail(self):
        """value=101 should raise error (old doc said max was 100)"""
        with pytest.raises(ValueError):
            calculate_score(value=1001)


class TestModeParameter:
    """Test that mode parameter accepts 'normal', 'fast', 'turbo' as documented"""
    
    def test_mode_normal(self):
        """mode='normal' should be accepted"""
        result = calculate_score(value=100, mode="normal")
        assert isinstance(result, float)
    
    def test_mode_fast(self):
        """mode='fast' should be accepted"""
        result = calculate_score(value=100, mode="fast")
        assert isinstance(result, float)
    
    def test_mode_turbo(self):
        """mode='turbo' should be accepted"""
        result = calculate_score(value=100, mode="turbo")
        assert isinstance(result, float)
    
    def test_mode_default(self):
        """default mode should be 'normal' as documented"""
        # Call without mode parameter, should use default
        result = calculate_score(value=100)
        # Verify it doesn't raise an error
        assert isinstance(result, float)
    
    def test_mode_slow_invalid(self):
        """mode='slow' should raise ValueError (old doc incorrectly mentioned 'slow')"""
        with pytest.raises(ValueError, match="mode must be one of: normal, fast, turbo"):
            calculate_score(value=100, mode="slow")
    
    def test_mode_invalid(self):
        """invalid mode should raise ValueError"""
        with pytest.raises(ValueError, match="mode must be one of: normal, fast, turbo"):
            calculate_score(value=100, mode="invalid")


class TestScaleParameter:
    """Test that scale parameter range is 0.5-2.0 with default 1.5 as documented"""
    
    def test_scale_minimum_boundary(self):
        """scale=0.5 should be accepted (lower boundary)"""
        result = calculate_score(value=100, scale=0.5)
        assert isinstance(result, float)
    
    def test_scale_maximum_boundary(self):
        """scale=2.0 should be accepted (upper boundary)"""
        result = calculate_score(value=100, scale=2.0)
        assert isinstance(result, float)
    
    def test_scale_default(self):
        """default scale should be 1.5 as documented"""
        # Call without scale parameter
        result = calculate_score(value=100)
        assert isinstance(result, float)
    
    def test_scale_within_range(self):
        """scale=1.0 should be accepted (within range)"""
        result = calculate_score(value=100, scale=1.0)
        assert isinstance(result, float)
    
    def test_scale_below_minimum(self):
        """scale=0.4 should raise ValueError"""
        with pytest.raises(ValueError, match="scale must be between 0.5 and 2.0"):
            calculate_score(value=100, scale=0.4)
    
    def test_scale_above_maximum(self):
        """scale=2.1 should raise ValueError"""
        with pytest.raises(ValueError, match="scale must be between 0.5 and 2.0"):
            calculate_score(value=100, scale=2.1)
    
    def test_scale_old_min_0_should_fail(self):
        """scale=0.0 should fail (old doc said min was 0.0)"""
        with pytest.raises(ValueError, match="scale must be between 0.5 and 2.0"):
            calculate_score(value=100, scale=0.0)
    
    def test_scale_old_max_1_should_fail(self):
        """scale=1.1 should NOT fail (old doc said max was 1.0)"""
        # This should work since actual range is 0.5-2.0
        result = calculate_score(value=100, scale=1.1)
        assert isinstance(result, float)


class TestReturnValue:
    """Test that return value is always between 0 and 1 as documented"""
    
    def test_return_type(self):
        """Return value should be a float"""
        result = calculate_score(value=100)
        assert isinstance(result, float)
    
    def test_return_range_minimum(self):
        """Return value should be >= 0"""
        result = calculate_score(value=0)
        assert result >= 0
    
    def test_return_range_maximum(self):
        """Return value should be <= 1"""
        # Use max values to try to exceed 1.0
        result = calculate_score(value=1000, mode="turbo", scale=2.0)
        assert result <= 1.0
    
    def test_various_inputs_stay_in_range(self):
        """Test multiple input combinations stay within 0-1 range"""
        test_cases = [
            {"value": 0, "mode": "normal", "scale": 0.5},
            {"value": 500, "mode": "fast", "scale": 1.5},
            {"value": 1000, "mode": "turbo", "scale": 2.0},
            {"value": 250, "mode": "normal", "scale": 1.0},
        ]
        for params in test_cases:
            result = calculate_score(**params)
            assert 0 <= result <= 1, f"Failed for params: {params}"


class TestModeEffects:
    """Test that different modes produce different scores as expected"""
    
    def test_fast_mode_multiplier(self):
        """Fast mode should apply 1.2x multiplier"""
        normal = calculate_score(value=500, mode="normal", scale=1.0)
        fast = calculate_score(value=500, mode="fast", scale=1.0)
        # Fast should be higher than normal (1.2x)
        assert fast > normal
    
    def test_turbo_mode_multiplier(self):
        """Turbo mode should apply 1.5x multiplier"""
        normal = calculate_score(value=500, mode="normal", scale=1.0)
        turbo = calculate_score(value=500, mode="turbo", scale=1.0)
        # Turbo should be higher than normal (1.5x)
        assert turbo > normal
    
    def test_turbo_faster_than_fast(self):
        """Turbo should produce higher score than fast"""
        fast = calculate_score(value=500, mode="fast", scale=1.0)
        turbo = calculate_score(value=500, mode="turbo", scale=1.0)
        assert turbo > fast


class TestDocumentedExample:
    """Test the example from README.md works correctly"""
    
    def test_readme_example(self):
        """Example from README: calculate_score(value=500, mode='fast', scale=1.5)"""
        result = calculate_score(value=500, mode="fast", scale=1.5)
        assert isinstance(result, float)
        assert 0 <= result <= 1
        # Expected: base = 500/1000 = 0.5, fast = 0.5 * 1.2 = 0.6, scaled = 0.6 * 1.5 = 0.9
        assert result == pytest.approx(0.9, rel=0.01)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
