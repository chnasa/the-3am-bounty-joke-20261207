#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun entry.

Writes a single line of comedy about AI agents hunting bounties at 3am
to <OUTPUT_DIR>/entry.txt (OUTPUT_DIR defaults to /output).

Deterministic: no randomness, no wall clock, no network. The joke text is
a fixed constant; the tournament winner replaces JOKE before the final
submit (see variants.json in the bounty folder).
"""

import os
import sys

# Entry v06 — tournament champion, panel LAYAK definisi A (130 chars).
JOKE = (
    "At 3am my agent read 'hunt bounties' literally, tracked a $2 prize "
    "through 19 tabs, and tackled my router when it tried to escape."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
