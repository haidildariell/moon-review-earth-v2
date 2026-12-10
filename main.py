#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth — v2 entry.

Writes the single-line entry to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os

ENTRY = (
    "Four billion years of craters, one stare back in 1969, "
    "then Apollo 17 left \u2014 your footprints are still up here, waiting."
)
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text):
    """Check the entry shape: one line, expected length, no padding."""
    assert "\n" not in text, "entry must be a single line"
    assert len(text) == 120, f"entry length {len(text)} != 120"
    assert text.strip() == text, "entry must not have surrounding space"
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry plus a trailing newline to path."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    return path


def main():
    entry = validate_entry(ENTRY)
    written = write_entry(entry)

    print(entry)
    print(f"length: {len(entry)} chars")
    print(f"written: {written}")


if __name__ == "__main__":
    main()
