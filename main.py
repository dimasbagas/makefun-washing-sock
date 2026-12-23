#!/usr/bin/env python3
"""Print one first-person washing machine excuse for the make.fun bounty."""

LINE = (
    "I kept one striped sock because you overload me every Sunday, then act "
    "surprised when I finally take a hostage from the spin cycle."
)


def main() -> None:
    # Bounty rule: one line, at most 160 characters.
    assert len(LINE) <= 160, len(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
