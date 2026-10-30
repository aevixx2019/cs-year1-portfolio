# Unit Converter

A command-line converter for length, weight and temperature.

## Supported units

- **Length:** mm, cm, m, km, in, ft, mi
- **Weight:** g, kg, oz, lb
- **Temperature:** c (Celsius), f (Fahrenheit), k (Kelvin)

## Run

```bash
py converter.py
```

Example: category `length`, value `5`, from `km`, to `mi` gives `5.0 km = 3.107 mi`.

## Test

```bash
py -m pytest
```

## Skills Practised

- Dictionaries as lookup tables
- Converting through a base unit
- Raising and handling `ValueError`
- Parametrised pytest tests
