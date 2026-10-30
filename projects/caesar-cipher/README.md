# Caesar Cipher

A command-line tool that encrypts and decrypts messages with the Caesar cipher, and can brute-force a message by trying all 25 shifts.

## Run

```bash
py caesar.py
```

Example: encrypting `Hello, World!` with shift `3` gives `Khoor, Zruog!`.

## Test

```bash
py -m pytest
```

## Security note

The Caesar cipher is a historical cipher and is **not secure**. With only 25 possible shifts, anyone can break it in seconds, which is exactly what the brute-force option shows. Modern systems use algorithms such as AES.

## Skills Practised

- Character codes with `ord()` and `chr()`
- The modulo operator for wrapping around
- Dictionaries and comprehensions
- Basic cryptography ideas
- Parametrised pytest tests
