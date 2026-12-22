#!/usr/bin/env python3
"""One egg, one seriously upgraded breakfast.

Writes the line to /output/entry.txt (the competition gate) and also
prints it to stdout, exactly one line, nothing else.
"""

import os

LINE = (
    "Fry one egg in brown butter, finish with a spoon of soy sauce, and "
    "slide it onto hot rice — salty, nutty, ready in three minutes."
)


def main() -> None:
    text = LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
