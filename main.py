#!/usr/bin/env python3
"""Print a one-line excuse from a washing machine that ate one sock."""

import os

LINE = (
    "Yes, I ate the striped sock; after three years of pocket tissues "
    "bursting in my drum, I took a hostage and pocket checks are my ransom."
)


def write_entry(text):
    here = os.path.dirname(os.path.abspath(__file__))
    targets = ["/output/entry.txt", os.path.join(here, "output", "entry.txt")]
    for target in targets:
        try:
            folder = os.path.dirname(target)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(text + "\n")
            return target
        except OSError:
            continue
    return None


def main():
    assert len(LINE) <= 160, f"line too long: {len(LINE)} characters"
    assert "\n" not in LINE
    path = write_entry(LINE)
    print(LINE)
    print(f"({len(LINE)} characters, written to {path})")


if __name__ == "__main__":
    main()
