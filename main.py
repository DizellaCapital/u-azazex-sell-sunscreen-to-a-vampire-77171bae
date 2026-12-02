#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — entry program.

Writes a single line (at most 199 characters) that sells sunscreen
to a vampire, to entry.txt inside the output directory the harness
provides (MAKEFUN_OUTPUT_DIR, default /output).
"""
import os

LINE = (
    "At 6 a.m. on the boardwalk, I sold Count Vlad a bottle of SPF 100 "
    "\u2014 he wore it to his daughter's noon wedding and danced in the "
    "sun for the first time in 400 years."
)


def main():
    if not 1 <= len(LINE) <= 199:
        raise ValueError("entry line must be 1-199 characters, got %d" % len(LINE))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print("wrote %d chars to %s" % (len(LINE), path))


if __name__ == "__main__":
    main()
