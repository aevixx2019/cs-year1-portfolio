# Python Basics

## Variables and data types

```python
name = "Sam"        # str
age = 18            # int
height = 1.75       # float
is_student = True   # bool
```

## Conditionals

```python
if age >= 18:
    print("Adult")
elif age >= 13:
    print("Teenager")
else:
    print("Child")
```

## Loops

```python
for i in range(3):
    print(i)

count = 0
while count < 3:
    count += 1
```

## Functions

```python
def add(a, b):
    """Return the sum of a and b."""
    return a + b
```

## Lists and dictionaries

```python
scores = [70, 85, 90]
scores.append(100)

student = {"name": "Sam", "course": "Computer Science"}
print(student["course"])
```

## Error handling

```python
try:
    number = int(input("Enter a number: "))
except ValueError:
    print("That was not a number.")
```
