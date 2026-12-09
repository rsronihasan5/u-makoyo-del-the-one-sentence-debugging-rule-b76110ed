#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes one debugging rule (180 characters) to /output/entry.txt.
Python standard library only; deterministic output.
"""

import os

RULE = (
    "When a call returns success but nothing changed, stop trusting the "
    "status code and assert the side effect: read back the row, the file, "
    "the message, before you debug anything else."
)


def main():
    # The gate requires 1-200 UTF-8 characters, not only whitespace.
    assert 1 <= len(RULE) <= 200 and RULE.strip(), "rule out of bounds"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
