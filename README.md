# Scoring Module

The `calculate_score` function computes a score between **0 and 1** based on three parameters:

### Parameters

- **value** (int): Must be between **0 and 100**.
- **mode** (str): Accepts `"fast"` or `"slow"`.  
  Default: `"fast"`
- **scale** (float, optional): Defaults to **1.0**.  
  Must be within the range **0.0 to 1.0**.

### Returns
A float between **0 and 1**.

### Example
```python
from scoring import calculate_score
result = calculate_score(value=50, mode="slow", scale=0.5)
print(result)
```
