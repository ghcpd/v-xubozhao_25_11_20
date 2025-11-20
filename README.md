# Scoring Module

The `calculate_score` function computes a score between **0 and 1** based on three parameters.

## Parameters

- **value** (`int`): Must be between **0 and 1000** (inclusive).
- **mode** (`str`): One of `"normal"`, `"fast"`, or `"turbo"`.  
  Default: `"normal"`  
  Multipliers: `fast` × **1.2**, `turbo` × **1.5**
- **scale** (`float`): Defaults to **1.5**.  
  Must be within the range **0.5 to 2.0** (inclusive).

## Scoring logic

1. `base = value / 1000`
2. Apply mode multiplier (`fast`: ×1.2, `turbo`: ×1.5)
3. Multiply by `scale`
4. Cap the result at **1.0**

## Returns
A float between **0 and 1** (inclusive).

## Examples
```python
from scoring import calculate_score

calculate_score(500)                         # 0.75  (0.5 * 1.5)
calculate_score(500, mode="fast", scale=1.0)  # 0.6   (0.5 * 1.2)
calculate_score(900, mode="turbo", scale=2.0) # 1.0   (capped)
```
