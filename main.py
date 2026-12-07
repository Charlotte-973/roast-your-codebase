#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase -- entry program.

Writes a single-line roast of a messy codebase to /output/entry.txt.
Standard library only; no network access, no reads outside this repo.
"""

import os

ROAST = (
    "There's a function in this repo called tempFinal_v2_REAL() that's been "
    "running production for three years \u2014 nobody knows what it does, and "
    "the only person who did left in 2021."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ROAST)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
