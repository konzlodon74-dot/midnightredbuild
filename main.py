#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse — writes one line to /output/entry.txt."""

import os
import sys

LINE = "Midnight, build still red — I named my flaky test 'confidence' and now it fails every time I believe in it."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def validate(text):
    if not isinstance(text, str):
        raise TypeError("line must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if not (1 <= len(text) <= 180):
        raise ValueError(f"line length {len(text)} outside 1-180")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    text.encode("utf-8")
    return text


def main():
    line = validate(LINE)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        print("round-trip verification failed", file=sys.stderr)
        return 1
    print(len(line))
    return 0


if __name__ == "__main__":
    sys.exit(main())
