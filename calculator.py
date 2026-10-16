
# My First Python Calculator

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def power(a, b):
    return a ** b


while True:
    try:
        num1 = float(input("Enter the first number: "))
        operator = input("Enter an operator (+, -, *, /, **): ")
        num2 = float(input("Enter the second number: "))

        if operator == "+":
            print("Result:", add(num1, num2))

        elif operator == "-":
            print("Result:", subtract(num1, num2))

        elif operator == "*":
            print("Result:", multiply(num1, num2))

        elif operator == "**":
            print("Result:", power(num1, num2))

        elif operator == "/":
            if num2 != 0:
                print("Result:", divide(num1, num2))
            else:
                print("Error: Cannot divide by zero")

        else:
            print("Invalid operator")

    except ValueError:
        print("Error: Please enter a valid number")

    again = input("Calculate again? (y/n): ").lower()

    if again != "y":
        print("Thank you for using my calculator!")
        break
