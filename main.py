#!/usr/bin/env python3
"""The Router's Alibi - writes one funny line to /output/entry.txt."""

LINE = (
    "I didn't drop you. I heard you tell your boss your connection is "
    "rock solid, and I simply couldn't let a lie like that stand."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # One line, router's own voice: a flimsy excuse with a swerve.
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} chars, must be 1-140")
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
