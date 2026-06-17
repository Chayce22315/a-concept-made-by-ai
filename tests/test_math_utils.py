"""Tests for concept.math_utils."""

import pytest

from concept.math_utils import (
    clamp,
    fibonacci,
    gcd,
    is_prime,
    lcm,
    lerp,
    mean,
    median,
    std_dev,
    variance,
)


class TestClamp:
    def test_within_range(self):
        assert clamp(5, 0, 10) == 5

    def test_below(self):
        assert clamp(-1, 0, 10) == 0

    def test_above(self):
        assert clamp(15, 0, 10) == 10

    def test_invalid_range(self):
        with pytest.raises(ValueError):
            clamp(5, 10, 0)


class TestLerp:
    def test_start(self):
        assert lerp(0, 10, 0) == 0

    def test_end(self):
        assert lerp(0, 10, 1) == 10

    def test_mid(self):
        assert lerp(0, 10, 0.5) == 5


class TestMean:
    def test_basic(self):
        assert mean([1, 2, 3]) == 2.0

    def test_empty(self):
        with pytest.raises(ValueError):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([3, 1, 2]) == 2

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single(self):
        assert median([7]) == 7

    def test_empty(self):
        with pytest.raises(ValueError):
            median([])


class TestVariance:
    def test_basic(self):
        assert variance([2, 4, 4, 4, 5, 5, 7, 9]) == 4.0

    def test_identical(self):
        assert variance([5, 5, 5]) == 0.0

    def test_empty(self):
        with pytest.raises(ValueError):
            variance([])


class TestStdDev:
    def test_basic(self):
        assert std_dev([2, 4, 4, 4, 5, 5, 7, 9]) == 2.0


class TestGcd:
    def test_basic(self):
        assert gcd(12, 8) == 4

    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_with_zero(self):
        assert gcd(5, 0) == 5

    def test_negative(self):
        assert gcd(-12, 8) == 4


class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12

    def test_with_zero(self):
        assert lcm(0, 5) == 0

    def test_same(self):
        assert lcm(7, 7) == 7


class TestIsPrime:
    def test_primes(self):
        for n in [2, 3, 5, 7, 11, 13, 97]:
            assert is_prime(n) is True

    def test_non_primes(self):
        for n in [0, 1, 4, 6, 9, 15, 25, 49, 100]:
            assert is_prime(n) is False

    def test_negative(self):
        assert is_prime(-3) is False


class TestFibonacci:
    def test_zero(self):
        assert fibonacci(0) == []

    def test_one(self):
        assert fibonacci(1) == [0]

    def test_ten(self):
        assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
