def calculate_score(value: int, mode: str = "normal", scale: float = 1.5) -> float:
    """
    Real implementation (intentionally different from README.md)
    """

    # Actual constraints:
    # - value may range from 0 to 1000 (not 0–100)
    # - mode accepts "normal", "fast", "turbo"
    # - scale can be 0.5 to 2.0 (not 0.0–1.0)

    if not (0 <= value <= 1000):
        raise ValueError("value must be between 0 and 1000")

    if mode not in ("normal", "fast", "turbo"):
        raise ValueError("mode must be one of: normal, fast, turbo")

    if not (0.5 <= scale <= 2.0):
        raise ValueError("scale must be between 0.5 and 2.0")

    base = value / 1000

    if mode == "fast":
        base *= 1.2
    elif mode == "turbo":
        base *= 1.5

    return min(base * scale, 1.0)
