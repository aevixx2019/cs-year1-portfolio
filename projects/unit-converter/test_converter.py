"""Unit tests for converter.py. Run with: pytest"""

import pytest

from converter import (
    convert,
    convert_length,
    convert_temperature,
    convert_weight,
)


@pytest.mark.parametrize(
    "value, from_unit, to_unit, expected",
    [
        (1, "km", "m", 1000),
        (100, "cm", "m", 1),
        (1, "mi", "km", 1.609344),
        (12, "in", "ft", 1),
        (5, "m", "m", 5),
    ],
)
def test_length(value, from_unit, to_unit, expected):
    assert convert_length(value, from_unit, to_unit) == pytest.approx(expected)


@pytest.mark.parametrize(
    "value, from_unit, to_unit, expected",
    [
        (1, "kg", "g", 1000),
        (1, "lb", "oz", 16),
        (1, "kg", "lb", 2.2046226),
    ],
)
def test_weight(value, from_unit, to_unit, expected):
    assert convert_weight(value, from_unit, to_unit) == pytest.approx(expected, rel=1e-5)


@pytest.mark.parametrize(
    "value, from_unit, to_unit, expected",
    [
        (0, "c", "f", 32),
        (100, "c", "f", 212),
        (32, "f", "c", 0),
        (0, "c", "k", 273.15),
        (273.15, "k", "c", 0),
        (-40, "c", "f", -40),
    ],
)
def test_temperature(value, from_unit, to_unit, expected):
    assert convert_temperature(value, from_unit, to_unit) == pytest.approx(expected)


def test_unknown_unit_raises_error():
    with pytest.raises(ValueError):
        convert_length(1, "parsec", "m")


def test_unknown_category_raises_error():
    with pytest.raises(ValueError):
        convert("volume", 1, "l", "ml")


def test_convert_ignores_case_and_spaces():
    assert convert("length", 1, " KM ", "M") == pytest.approx(1000)
