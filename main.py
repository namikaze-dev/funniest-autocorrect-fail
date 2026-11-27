#!/usr/bin/env python3
"""make.fun entry: Funniest Autocorrect Fail.

Writes one line to /output/entry.txt: a hilarious autocorrect fail.
"""

TEXT = "Dinner's at seven, I'm making pastor and garlic bread."


def main() -> None:
    import os

    assert 1 <= len(TEXT) <= 199, "entry must be 1-199 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
