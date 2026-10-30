"""Unit tests for guessing_game.py. Run with: pytest"""

import guessing_game


def fake_inputs(monkeypatch, answers):
    """Make input() return the given answers one by one."""
    answers = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _prompt="": next(answers))


def test_get_guess_ignores_invalid_input(monkeypatch):
    fake_inputs(monkeypatch, ["abc", "500", "42"])
    assert guessing_game.get_guess(1, 100) == 42


def test_play_wins_on_correct_guess(monkeypatch):
    monkeypatch.setattr(guessing_game.random, "randint", lambda a, b: 50)
    fake_inputs(monkeypatch, ["50"])
    assert guessing_game.play() is True


def test_play_loses_after_max_attempts(monkeypatch):
    monkeypatch.setattr(guessing_game.random, "randint", lambda a, b: 50)
    fake_inputs(monkeypatch, ["1", "2", "3"])
    assert guessing_game.play(max_attempts=3) is False
