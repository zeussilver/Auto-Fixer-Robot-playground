import pytest
from math_functions import factorial, power


def test_factorial_zero():
    assert factorial(0) == 1


def test_factorial_one():
    assert factorial(1) == 1


def test_factorial_five():
    assert factorial(5) == 120


def test_factorial_three():
    assert factorial(3) == 6


def test_factorial_negative():
    with pytest.raises(ValueError):
        factorial(-1)


def test_power():
    assert power(2, 3) == 8
    assert power(5, 0) == 1
