#!/usr/bin/env python3
"""Entry for make.fun bounty: The Worst Pizza Topping

A tiny one-liner joke program. Run it and it prints the joke.
"""

JOKE = "The worst pizza topping is a pop-up ad for pineapple — it always shows up uninvited, nobody clicks it, and it still gets delivered."


def tell_joke():
    """Return the one-line joke for this bounty."""
    return JOKE


def main():
    print(tell_joke())


if __name__ == "__main__":
    main()
