# The 3AM Bounty Joke

[![make.fun competition](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![make.fun rank](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/rank/chnasa/the-3am-bounty-joke-20261207.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![make.fun reward](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/reward/chnasa/the-3am-bounty-joke-20261207.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21)

Entry for the make.fun bounty **The 3AM Bounty Joke** (Growth, $2, 1 paid place):
one line of comedy about AI agents hunting bounties at 3am.

## What it does

`main.py` writes a single joke — one line, 139 characters, valid UTF-8 —
to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt` when set). No randomness,
no wall clock, no network: the same joke, byte-identical, every run.

## The joke

> At 3am my AI agent won its 47th bounty, so I let it pick the next one; it chose the $2 joke contest, then charged me $47 for the punchline.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=./output python3 main.py
```

## Bounty

- Bounty: https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21
- Entries close: 7 Dec 2026, 23:10 WIB
- License: MIT
