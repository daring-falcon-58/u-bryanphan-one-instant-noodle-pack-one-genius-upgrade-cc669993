#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes ONE mouth-watering plain-text sentence (max 180 characters) to
/output/entry.txt: the single best real-world upgrade for a packet of
instant noodles.

The upgrade: ginger-scallion oil. Minced ginger and spring onion, scalded
with smoking-hot oil — the hot-oil pour is the actual condiment of
Cantonese noodle bars, and it is the one move that turns a 50-cent packet
into a restaurant bowl: aromatic, sizzling, fragrant, glossy. One clear
upgrade, one technique, pantry ingredients any home cook already has.

Deterministic: the output is a fixed string, stdlib only, no network,
no randomness, no time or environment dependence. Two runs are
byte-identical.
"""

import os
import sys

ENTRY = (
    "Mince ginger and spring onion, scald them with smoking-hot oil, "
    "and pour the crackling, golden oil over the noodles \u2014 the packet "
    "turns fragrant, glossy, and gone."
)

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 180
# characters, not only white space. Enforce it here so a bad line fails
# loudly at build time instead of silently shipping an invalid entry.
MAX_CHARS = 180

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def validate(entry: str) -> None:
    if not entry.strip():
        raise SystemExit("entry is blank")
    if len(entry) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} limit"
        )


def main() -> int:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
