"""Unit tests for calculator.py. Run with: pytest"""

import pytest

from calculator import calculate


@pytest.mark.parametrize(
    "a, operator, b, expected",
    [
        (2, "+", 3, 5),
        (5, "-", 3, 2),
        (4, "*", 3, 12),
        (10, "/", 4, 2.5),
        (2, "**", 3, 8),
        (-2, "+", -3, -5),
        (-2, "*", 3, -6),
        (0, "**", 0, 1),
    ],
)
def test_basic_operations(a, operator, b, expected):
    assert calculate(a, operator, b) == expected


def test_decimal_addition():
    assert calculate(0.5, "+", 0.25) == pytest.approx(0.75)


def test_divide_by_zero_raises_error():
    with pytest.raises(ZeroDivisionError):
        calculate(5, "/", 0)


def test_unknown_operator_raises_error():
    with pytest.raises(KeyError):
        calculate(1, "%", 2)
