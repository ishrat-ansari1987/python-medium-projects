#!/usr/bin/env python3
"""Tiny calculator with basic operations."""


def add(a, b):
    # simple addition
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    # default: raise a clear message
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def main():
    # example calculation
    print("Add:", add(24, 6))
    print("Subtract:", subtract(24, 6))
    print("Multiply:", multiply(24, 6))
    print("Divide:", round(divide(24, 6), 2))


if __name__ == "__main__":
    main()
