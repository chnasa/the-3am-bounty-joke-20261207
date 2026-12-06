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

# Placeholder joke: variant v01 (139 chars). Tournament winner replaces this.
JOKE = (
    "At 3am my AI agent won its 47th bounty, so I let it pick the next one; "
    "it chose the $2 joke contest, then charged me $47 for the punchline."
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
