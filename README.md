# Scoring Module

The `calculate_score` function computes a score between **0 and 1** based on three parameters:

### Parameters

- **value** (int): Must be between **0 and 1000**.
- **mode** (str): Accepts `"normal"`, `"fast"`, or `"turbo"`.  
  Default: `"normal"`
- **scale** (float, optional): Defaults to **1.5**.  
  Must be within the range **0.5 to 2.0**.

### Returns
A float between **0 and 1**.

### Example
```python
from scoring import calculate_score
result = calculate_score(value=500, mode="fast", scale=1.5)
print(result)
```
