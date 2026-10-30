"""A command-line unit converter for length, weight and temperature."""

LENGTH_IN_METRES = {
    "mm": 0.001,
    "cm": 0.01,
    "m": 1.0,
    "km": 1000.0,
    "in": 0.0254,
    "ft": 0.3048,
    "mi": 1609.344,
}

WEIGHT_IN_KILOGRAMS = {
    "g": 0.001,
    "kg": 1.0,
    "oz": 0.028349523125,
    "lb": 0.45359237,
}

TEMPERATURE_UNITS = ("c", "f", "k")

CATEGORIES = ("length", "weight", "temperature")


def convert_with_factors(value: float, from_unit: str, to_unit: str, factors: dict) -> float:
    """Convert using a table of factors relative to a base unit."""
    if from_unit not in factors or to_unit not in factors:
        raise ValueError(f"Unknown unit. Choose from: {', '.join(factors)}")
    return value * factors[from_unit] / factors[to_unit]


def convert_length(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a length between units."""
    return convert_with_factors(value, from_unit, to_unit, LENGTH_IN_METRES)


def convert_weight(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a weight between units."""
    return convert_with_factors(value, from_unit, to_unit, WEIGHT_IN_KILOGRAMS)


def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a temperature between Celsius, Fahrenheit and Kelvin."""
    if from_unit not in TEMPERATURE_UNITS or to_unit not in TEMPERATURE_UNITS:
        raise ValueError(f"Unknown unit. Choose from: {', '.join(TEMPERATURE_UNITS)}")

    if from_unit == "c":
        celsius = value
    elif from_unit == "f":
        celsius = (value - 32) * 5 / 9
    else:
        celsius = value - 273.15

    if to_unit == "c":
        return celsius
    if to_unit == "f":
        return celsius * 9 / 5 + 32
    return celsius + 273.15


def convert(category: str, value: float, from_unit: str, to_unit: str) -> float:
    """Convert a value in the given category."""
    from_unit = from_unit.strip().lower()
    to_unit = to_unit.strip().lower()
    if category == "length":
        return convert_length(value, from_unit, to_unit)
    if category == "weight":
        return convert_weight(value, from_unit, to_unit)
    if category == "temperature":
        return convert_temperature(value, from_unit, to_unit)
    raise ValueError(f"Unknown category. Choose from: {', '.join(CATEGORIES)}")


def get_number(prompt: str) -> float:
    """Ask until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Error: Please enter a valid number.")


def main() -> None:
    """Run the converter until the user quits."""
    print("Unit Converter")
    print("Length: mm, cm, m, km, in, ft, mi")
    print("Weight: g, kg, oz, lb")
    print("Temperature: c, f, k")

    while True:
        category = input("Category (length/weight/temperature, or q to quit): ").strip().lower()
        if category == "q":
            print("Goodbye!")
            break
        if category not in CATEGORIES:
            print("Error: Please choose length, weight or temperature.")
            continue

        value = get_number("Value: ")
        from_unit = input("From unit: ")
        to_unit = input("To unit: ")

        try:
            result = convert(category, value, from_unit, to_unit)
            print(f"{value} {from_unit.strip().lower()} = {result:.4g} {to_unit.strip().lower()}")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
