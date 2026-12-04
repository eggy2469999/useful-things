#!/usr/bin/env python3
"""Generate secure random passwords.

Usage: python password_generator.py [length] [count]
"""
import secrets
import string
import sys

SYMBOLS = "!@#$%^&*-_=+"


def generate(length=20):
    chars = string.ascii_letters + string.digits + SYMBOLS
    while True:
        pw = "".join(secrets.choice(chars) for _ in range(length))
        if (any(c.islower() for c in pw) and any(c.isupper() for c in pw)
                and any(c.isdigit() for c in pw) and any(c in SYMBOLS for c in pw)):
            return pw


if __name__ == "__main__":
    length = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    count = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    for _ in range(count):
        print(generate(max(length, 8)))
