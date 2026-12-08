#!/usr/bin/env python3
"""One Packet, One Genius Upgrade entry.

Writes one vivid sentence proposing the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl,
to /output/entry.txt. No network, no git history, no files
outside this repository are read.
"""

import os
import sys

ENTRY = (
    "Fry the seasoning in sizzling pork fat with smashed garlic and black "
    "vinegar, then toss the noodles in that crackling broth until every "
    "strand turns smoky, tangy and slick."
)

MIN_CHARS = 1
MAX_CHARS = 180


def main() -> int:
    os.umask(0o022)
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
