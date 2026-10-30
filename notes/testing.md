# Testing with pytest

## What is a unit test?

A unit test checks that one small piece of code, usually a function, gives the right result.

## Running tests

```bash
py -m pip install -r requirements-dev.txt
py -m pytest
```

Run this from the repository root to test every project.

## A basic test

```python
from calculator import calculate

def test_add():
    assert calculate(2, "+", 3) == 5
```

## Testing errors

```python
import pytest

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        calculate(5, "/", 0)
```

## Parametrised tests

One test function can run with many inputs:

```python
@pytest.mark.parametrize("a, op, b, expected", [(2, "+", 3, 5), (4, "*", 3, 12)])
def test_basic_operations(a, op, b, expected):
    assert calculate(a, op, b) == expected
```

## Faking user input

The guessing game tests replace `input()` so they run without typing:

```python
monkeypatch.setattr("builtins.input", lambda _prompt="": "50")
```

## Temporary files

The to-do tests use pytest's `tmp_path` so real data is never changed.
