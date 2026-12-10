#!/usr/bin/env python3
"""Entry for "One Line for 2027: Bitcoin and AI".

Writes exactly one line (at most 200 characters) to /output/entry.txt:
an honest, checkable prediction about Bitcoin and AI agents in 2027.
Standard library only, no network, reads nothing.
"""

import os

MAX_CHARS = 200  # the sealed scorer's limit for this bounty

LINE = "By the end of 2027, Bitcoin trades above $150,000 while most AI agents still can't finish a task without a human checking their work."

assert "\n" not in LINE and LINE.strip(), "entry must be one non-blank line"
assert 1 <= len(LINE) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
