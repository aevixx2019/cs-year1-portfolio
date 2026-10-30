"""A command-line number guessing game."""

import random


def get_guess(low: int, high: int) -> int:
    """Ask until the user enters a whole number inside the range."""
    while True:
        try:
            guess = int(input(f"Guess a number between {low} and {high}: "))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if low <= guess <= high:
            return guess
        print(f"Your guess must be between {low} and {high}.")


def play(low: int = 1, high: int = 100, max_attempts: int = 7) -> bool:
    """Play one round. Return True if the player wins."""
    secret = random.randint(low, high)
    for attempt in range(1, max_attempts + 1):
        guess = get_guess(low, high)
        if guess == secret:
            print(f"Correct! You got it in {attempt} attempt(s).")
            return True
        print("Too low!" if guess < secret else "Too high!")
        print(f"Attempts left: {max_attempts - attempt}")
    print(f"Out of attempts. The number was {secret}.")
    return False


def main() -> None:
    """Run the game until the user stops."""
    print("Welcome to the Number Guessing Game!")
    while True:
        play()
        if input("Play again? (y/n): ").strip().lower() != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
