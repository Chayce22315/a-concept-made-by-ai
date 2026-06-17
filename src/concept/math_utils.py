"""Mathematical helper functions."""

from __future__ import annotations

import math
from typing import Sequence


def clamp(value: float, lo: float, hi: float) -> float:
    """Clamp *value* between *lo* and *hi*."""
    if lo > hi:
        raise ValueError("lo must be <= hi")
    return max(lo, min(hi, value))


def lerp(a: float, b: float, t: float) -> float:
    """Linearly interpolate between *a* and *b* by factor *t* (0..1)."""
    return a + (b - a) * t


def mean(values: Sequence[float]) -> float:
    """Return the arithmetic mean of *values*."""
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)


def median(values: Sequence[float]) -> float:
    """Return the median of *values*."""
    if not values:
        raise ValueError("values must not be empty")
    sorted_v = sorted(values)
    n = len(sorted_v)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_v[mid - 1] + sorted_v[mid]) / 2
    return sorted_v[mid]


def variance(values: Sequence[float]) -> float:
    """Return the population variance of *values*."""
    if not values:
        raise ValueError("values must not be empty")
    m = mean(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def std_dev(values: Sequence[float]) -> float:
    """Return the population standard deviation of *values*."""
    return math.sqrt(variance(values))


def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of *a* and *b*."""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    """Return the least common multiple of *a* and *b*."""
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


def is_prime(n: int) -> bool:
    """Return True if *n* is a prime number."""
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def fibonacci(n: int) -> list[int]:
    """Return the first *n* Fibonacci numbers."""
    if n <= 0:
        return []
    if n == 1:
        return [0]
    seq = [0, 1]
    for _ in range(2, n):
        seq.append(seq[-1] + seq[-2])
    return seq
