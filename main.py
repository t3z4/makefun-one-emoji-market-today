#!/usr/bin/env python3
"""Entry for make.fun competition u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7.

The entry is exactly one emoji: the blood drop, U+1FA78. Nothing else goes
into entry.txt: no words, no letters, no numbers, no trailing newline.
The blood drop in UTF-8 is 4 bytes (F0 9F A9 B8), so entry.txt is 4 bytes
and 1 character long.

Why this emoji, for today (Sat 6 Dec 2026): the market is a bloodbath.
Bitcoin fell a second leg overnight, about $52,300 to $42,400 (-16% in
24 hours, after Friday's -12% flush from $59,600), with ETH -17.5% and
SOL -15.6% alongside it. "Bloodbath" is the market's own word for a day
like this, and a single drop of blood says it at a glance: the joke
lands on something true about today's market, not a generic red day.

Gate: the competition requires entry.txt to hold 1 to 280 characters,
and this entry uses exactly 1. The program writes the blood drop, then
reads the file back and fails loudly if the bytes are anything else.

Stdlib only. The output directory is owned by the grader (it runs as
uid 65534), so this program never creates, chmods, or otherwise
touches the directory itself. It only writes and chmods the entry.txt
file inside it.
"""

import os
import sys

EMOJI = "\U0001fa78"  # BLOOD DROP

# The exact bytes entry.txt must hold: the blood drop in UTF-8, 4 bytes.
EXPECTED_BYTES = EMOJI.encode("utf-8")

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def verify(path: str) -> None:
    """Read entry.txt back and prove its bytes are exactly the blood drop.

    Fails loudly instead of shipping a broken entry if the write was
    truncated, re-encoded, or otherwise corrupted.
    """
    with open(path, "rb") as f:
        actual = f.read()
    if actual != EXPECTED_BYTES:
        sys.exit(
            f"self-check failed: entry.txt is {actual!r}, "
            f"expected {EXPECTED_BYTES!r}"
        )


def main() -> None:
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    os.chmod(path, 0o644)
    # Self-check: read the file back and prove its bytes are exactly the
    # blood drop in UTF-8 (4 bytes F0 9F A9 B8).
    verify(path)


if __name__ == "__main__":
    main()
