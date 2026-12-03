#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — entry program (stdlib only).

Writes the single winning one-liner to <output>/entry.txt.
The line is 113 characters, inside the gate of 1-199 characters.
"""

import os

ENTRY = "SPF 50: after 214 years in the dark, I finally watched my daughter's sunrise wedding. I cried. I did not combust."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
