#!/usr/bin/env python3
"""Release Notes From Real Life - entry.

Writes one brutally honest changelog line for an everyday habit
to /output/entry.txt. Deterministic, standard library only.
"""

import os

# Written verbatim, no trailing newline, so the gate counts exactly this line.
ENTRY = (
    'v2.1.0 \u2014 Fixed: "just one episode" now correctly ends at 03:12, '
    "four episodes later. Root cause: the Next button. [BUG-0312]"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
