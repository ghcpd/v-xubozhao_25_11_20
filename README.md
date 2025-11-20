# Scoring Module

The `calculate_score` function computes a normalized score and caps it between **0 and 1**.

### Parameters

- **value** (int): Must be between **0 and 1000**.
- **mode** (str, optional): Accepts "normal", "fast", or "turbo".
  Default: "normal"
- **scale** (float, optional): Defaults to **1.5**.
  Must be within the range **0.5 to 2.0**.

### Returns
A float between **0 and 1**.

### Example
```python
from scoring import calculate_score
result = calculate_score(value=500, mode="turbo", scale=1.0)
print(result)
```
