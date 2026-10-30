"""Unit tests for password_checker.py. Run with: pytest"""

import pytest

from password_checker import check_password, rating


def test_strong_password_gets_full_score():
    score, tips = check_password("Abcdef1!x")
    assert score == 5
    assert tips == []


def test_short_lowercase_password_is_weak():
    score, tips = check_password("abc")
    assert score == 1
    assert len(tips) == 4


def test_missing_symbol_gives_tip():
    score, tips = check_password("Abcdefg1")
    assert score == 4
    assert any("symbol" in tip for tip in tips)


@pytest.mark.parametrize(
    "score, expected",
    [(0, "Weak"), (2, "Weak"), (3, "Medium"), (4, "Medium"), (5, "Strong")],
)
def test_rating(score, expected):
    assert rating(score) == expected
