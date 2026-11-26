#!/usr/bin/env python3
"""make.fun bounty entry: The Worst Pizza Topping.

A public service announcement about the worst thing
anyone ever tried to put on a pizza. One line. No refunds.
"""

TOPPING = (
    "Worst pizza topping? A Terms and Conditions checkbox — "
    "nobody wants it, everybody has to accept it, and it still "
    "shows up on every single slice. Extra small print, no extra charge."
)


def topping():
    """Return the worst pizza topping, in one line."""
    return TOPPING


def main():
    print(topping())


if __name__ == "__main__":
    main()
