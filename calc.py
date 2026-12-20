"""Simple calculator functions used to practice CI."""


def add(a, b):
    """Return the sum of a and b."""
    return a + b


def divide(a, b):
    """Return a divided by b. Raise ValueError when b is zero."""
    if b == 0:
        raise ValueError("b must not be zero")
    return a / b
