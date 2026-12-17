#!/usr/bin/env python3
"""Wrong Century: The Time Traveller's Excuse — make.fun entry program.

Writes the one-line excuse to /output/entry.txt (program/v1 gate:
UTF-8 text, 1-140 characters, single line).
"""

import os

# Final entry (see docs/kandidat.md): excuse format up front, named $50
# stake lent out and due back in 2026, landing in 1526 gives it 500
# years of interest, systemic punchline — he has bought Portugal.
# 134 characters, 135 including the trailing newline (gate: <= 140).
ENTRY = (
    "Sorry, wrong century. I lent $50 due back in 2026; landing in 1526 "
    "means 500 years of interest, so I technically just bought Portugal."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY + "\n"
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(text) <= 140, f"entry breaks the 140-char gate: {len(text)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
