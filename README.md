# CS Year 1 Portfolio

A collection of Python projects, practice exercises, and notes from my first year studying Computer Science and AI.

## About Me

I am a first-year Computer Science and AI student building skills in programming, problem solving, algorithms, and version control.

## Skills

- Python programming
- Problem solving and algorithms
- Git and GitHub
- Debugging and error handling
- Automated testing with pytest and GitHub Actions
- Documentation

## Projects

| Project | Description | Skills Used |
|---|---|---|
| [Python Calculator](projects/calculator/) | Command-line calculator with five operations and unit tests | Functions, dictionaries, error handling, pytest |
| [Number Guessing Game](projects/number-guessing-game/) | Guess the random number in 7 attempts | Random module, loops, input validation, mocking input |
| [Password Checker](projects/password-checker/) | Scores password strength and gives improvement tips | String methods, tuples, security basics, pytest |
| [To-Do List](projects/todo-list/) | Add, complete and delete tasks saved to a JSON file | File handling, JSON, lists and dictionaries, pytest |
| [Unit Converter](projects/unit-converter/) | Converts length, weight and temperature | Dictionaries, base-unit conversion, parametrised pytest |
| [Caesar Cipher](projects/caesar-cipher/) | Encrypts, decrypts and brute-forces messages | Character codes, modulo, cryptography basics, pytest |

## Notes

- [Git basics](notes/git-basics.md)
- [Python basics](notes/python-basics.md)
- [Testing with pytest](notes/testing.md)

## Running a Project

Open a terminal in a project folder and run, for example:

```bash
py calculator.py
```

## Testing

All six projects have unit tests.

```bash
py -m pip install -r requirements-dev.txt
py -m pytest
```

Run these from the repository root to test every project at once. A GitHub Actions workflow in `.github/workflows/tests.yml` also runs the tests automatically on every push.

## Repository Structure

```text
.github/workflows/   Automated test workflow
projects/            One folder per project
notes/               Study notes
requirements-dev.txt Development dependencies
```

## Learning Goals

- Build more small Python projects
- Learn object-oriented programming
- Improve Git workflow with branches and pull requests
- Write clearer technical documentation
