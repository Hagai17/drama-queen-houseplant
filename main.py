#!/usr/bin/env python3
"""Drama Queen Houseplant.

Writes the single entry line to /output/entry.txt.
Bounty: u-adzinsyariif-drama-queen-houseplant-8e43dba3
Gate: /output/entry.txt must be UTF-8 text, 1-140 chars, one line.
"""

import os

ENTRY = "The watering can is three feet away. I have measured. I have had nothing else to do."


def main() -> None:
    entry = ENTRY.strip()
    assert 1 <= len(entry) <= 140, f"entry is {len(entry)} chars"
    assert "\n" not in entry, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(f"wrote {len(entry)} chars to {path}")


if __name__ == "__main__":
    main()
