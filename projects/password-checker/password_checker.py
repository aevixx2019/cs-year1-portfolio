"""A simple password strength checker."""

import string


def check_password(password: str) -> tuple[int, list[str]]:
    """Return a score out of 5 and a list of tips to improve the password."""
    score = 0
    tips = []

    if len(password) >= 8:
        score += 1
    else:
        tips.append("Use at least 8 characters.")

    if any(c.islower() for c in password):
        score += 1
    else:
        tips.append("Add a lowercase letter.")

    if any(c.isupper() for c in password):
        score += 1
    else:
        tips.append("Add an uppercase letter.")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        tips.append("Add a number.")

    if any(c in string.punctuation for c in password):
        score += 1
    else:
        tips.append("Add a symbol such as ! or @.")

    return score, tips


def rating(score: int) -> str:
    """Turn a score into a rating."""
    if score <= 2:
        return "Weak"
    if score <= 4:
        return "Medium"
    return "Strong"


def main() -> None:
    """Ask for passwords and rate them."""
    print("Password Strength Checker")
    while True:
        password = input("Enter a password (or press Enter to quit): ")
        if not password:
            print("Goodbye!")
            break
        score, tips = check_password(password)
        print(f"Score: {score}/5 - {rating(score)}")
        for tip in tips:
            print(f"- {tip}")


if __name__ == "__main__":
    main()
