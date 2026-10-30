"""Unit tests for caesar.py. Run with: pytest"""

import pytest

from caesar import brute_force, decrypt, encrypt


def test_encrypt_known_example():
    assert encrypt("Hello, World!", 3) == "Khoor, Zruog!"


def test_decrypt_known_example():
    assert decrypt("Khoor, Zruog!", 3) == "Hello, World!"


def test_wraps_around_alphabet():
    assert encrypt("xyz", 3) == "abc"


def test_negative_and_large_shifts():
    assert encrypt("abc", -1) == "zab"
    assert encrypt("abc", 29) == encrypt("abc", 3)


def test_non_letters_unchanged():
    assert encrypt("123 !?", 5) == "123 !?"


@pytest.mark.parametrize("shift", range(0, 26))
def test_round_trip(shift):
    message = "Meet me at 9, Alice."
    assert decrypt(encrypt(message, shift), shift) == message


def test_brute_force_contains_original():
    secret = encrypt("attack at dawn", 7)
    assert "attack at dawn" in brute_force(secret).values()
    assert brute_force(secret)[7] == "attack at dawn"
