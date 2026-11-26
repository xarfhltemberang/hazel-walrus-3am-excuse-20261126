#!/usr/bin/env python3
"""The 3 AM Excuse — make.fun entry.

Writes a single-line excuse, in the voice of a hardware wallet refusing
to sign a transaction at 3 AM, to /output/entry.txt (no trailing newline).
Python 3 standard library only.
"""

import os

ENTRY = (
    "Union rules: my secure element won't sign between 3 and 4 AM. "
    "Last time I did, you bought a JPEG of a rock for 0.4 ETH."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
