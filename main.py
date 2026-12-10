#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — make.fun entry.

Writes one original excuse, a single line, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
and prints it to stdout. Deterministic, no network, no input.
"""

import os

ENTRY = "I stopped to let a duck cross the road, and it brought its whole extended family."

def build_entry():
    """Return the single excuse line, stripped of stray whitespace."""
    line = ENTRY.strip()
    if "\n" in line or not line:
        raise ValueError("entry must be exactly one non-empty line")
    if len(line) > 120:
        raise ValueError("entry must be at most 120 characters")
    if len(line.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    return line

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry() + "\n")
    os.chmod(path, 0o644)
    print(build_entry())

if __name__ == "__main__":
    main()
