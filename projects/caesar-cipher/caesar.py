"""A Caesar cipher tool: encrypt, decrypt and brute-force messages."""

ALPHABET_SIZE = 26


def shift_char(char: str, shift: int) -> str:
    """Shift one letter, keeping case. Non-letters are returned unchanged."""
    if char.isascii() and char.isalpha():
        base = ord("A") if char.isupper() else ord("a")
        return chr((ord(char) - base + shift) % ALPHABET_SIZE + base)
    return char


def encrypt(text: str, shift: int) -> str:
    """Encrypt text by shifting each letter forward."""
    return "".join(shift_char(char, shift) for char in text)


def decrypt(text: str, shift: int) -> str:
    """Decrypt text by shifting each letter backward."""
    return encrypt(text, -shift)


def brute_force(text: str) -> dict[int, str]:
    """Try every possible shift and return all candidate messages."""
    return {shift: decrypt(text, shift) for shift in range(1, ALPHABET_SIZE)}


def get_shift() -> int:
    """Ask until the user enters a whole number shift."""
    while True:
        try:
            return int(input("Shift (a whole number): "))
        except ValueError:
            print("Error: Please enter a whole number.")


def main() -> None:
    """Run the cipher menu."""
    print("Caesar Cipher")
    while True:
        choice = input("(e)ncrypt, (d)ecrypt, (b)rute force or (q)uit: ").strip().lower()
        if choice == "q":
            print("Goodbye!")
            break
        if choice not in ("e", "d", "b"):
            print("Error: Please choose e, d, b or q.")
            continue

        text = input("Message: ")
        if choice == "e":
            print(f"Encrypted: {encrypt(text, get_shift())}")
        elif choice == "d":
            print(f"Decrypted: {decrypt(text, get_shift())}")
        else:
            for shift, candidate in brute_force(text).items():
                print(f"Shift {shift:2}: {candidate}")


if __name__ == "__main__":
    main()
