"""A simple command-line calculator."""

OPERATORS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
    "**": lambda a, b: a ** b,
}


def get_number(prompt: str) -> float:
    """Repeatedly ask until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Error: Please enter a valid number.")


def get_operator() -> str:
    """Ask for a valid mathematical operator."""
    while True:
        operator = input("Enter an operator (+, -, *, /, **): ").strip()
        if operator in OPERATORS:
            return operator
        print("Error: Invalid operator.")


def calculate(a: float, operator: str, b: float) -> float:
    """Return the result of applying an operator to two numbers."""
    if operator == "/" and b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return OPERATORS[operator](a, b)


def main() -> None:
    """Run the calculator until the user chooses to stop."""
    print("Welcome to my Python calculator!")

    while True:
        num1 = get_number("Enter the first number: ")
        operator = get_operator()
        num2 = get_number("Enter the second number: ")

        try:
            result = calculate(num1, operator, num2)
            print(f"Result: {result}")
        except ZeroDivisionError as error:
            print(f"Error: {error}")

        again = input("Calculate again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for using my calculator!")
            break


if __name__ == "__main__":
    main()
