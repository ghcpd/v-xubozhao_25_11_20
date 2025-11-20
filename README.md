# Scoring Module

The `calculate_score` function computes a score between **0 and 1** based on three parameters.

### Parameters

- **value** (int or float): Numeric input used to compute the base score. Must be between **0 and 1000**, inclusive. The function accepts integer and floating-point values; the value is treated numerically.
- **mode** (str): Accepts `"normal"`, `"fast"`, or `"turbo"` (strings only).  
  Default: `"normal"`.
  - `normal`: no multiplier (1.0)
  - `fast`: multiplies base score by **1.2**
  - `turbo`: multiplies base score by **1.5**
- **scale** (float, optional): Numeric scaling factor. Defaults to **1.5**.  
  Must be within the inclusive range **0.5 to 2.0**.

### Behavior / Exceptions
- The function enforces bounds and valid modes at runtime and raises `ValueError` for:
  - `value` outside `[0, 1000]`
  - `mode` not in `{"normal","fast","turbo"}`
  - `scale` outside `[0.5, 2.0]`

### Returns
Returns a `float` between **0 and 1** (inclusive). The result is calculated as `min((value / 1000) * mode_multiplier * scale, 1.0)`, where `mode_multiplier` is `1.0` for `normal`, `1.2` for `fast`, and `1.5` for `turbo`.

### Examples
```python
from scoring import calculate_score

# Default behavior (mode="normal", scale=1.5):
result_default = calculate_score(value=500)
# base = 500/1000 = 0.5; result = 0.5 * 1.5 = 0.75

# Using "fast" mode and a custom scale
result_fast = calculate_score(value=100, mode="fast", scale=1.0)
# base = 100/1000 = 0.1; mode multiplier = 1.2; result = 0.1 * 1.2 * 1.0 = 0.12

print(result_default, result_fast)
```
