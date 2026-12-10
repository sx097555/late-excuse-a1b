#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — make.fun bounty entry.

Writes one line (max 200 characters) to /output/entry.txt.
The line is validated before writing: it must be a single line of
1-200 characters, so the sealed gate scorer accepts it.
"""

import os
import sys

ENTRY = "Sorry I'm late \u2014 my cat walked across my laptop and emailed my boss 'I quit', so I had to come in person to un-quit."


def main() -> None:
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(ENTRY) <= 200:
        print(f"error: entry is {len(ENTRY)} chars, must be 1-200", file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
