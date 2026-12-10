#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

Writes one line: the note a neglected houseplant leaves for the
person who forgot to water it. Deterministic, stdlib only.
"""

import os

ENTRY = (
    "No rush at all — my leaves have only been drooping since Tuesday, "
    "and I do so enjoy watching you water everything except me."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
MAX_CHARS = 200


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} characters, outside the 1-200 gate"
        )
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
