#!/usr/bin/env python3
"""The Router's Alibi — make.fun entry.

Writes one funny line, the WiFi router's excuse for dropping the
connection at the worst possible moment, to /output/entry.txt.
Deterministic: the same line every run.
"""

import os

ENTRY = (
    "I didn't drop you \u2014 I faked my own death so your smart fridge "
    "would stop asking me for the WiFi password."
)


def main() -> None:
    line = ENTRY.strip()
    if not 1 <= len(line) <= 140:
        raise ValueError(
            f"entry must be 1-140 characters, got {len(line)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
