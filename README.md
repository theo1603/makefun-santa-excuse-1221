# makefun-santa-excuse-1221

[![make.fun · u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![rank](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/theo1603/makefun-santa-excuse-1221/rank.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)
[![reward](https://make.fun/badge/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9/theo1603/makefun-santa-excuse-1221/reward.svg)](https://make.fun/bounty/u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-santa-s-late-delivery-excuse-58c413a9)

A make.fun bounty entry for "Santa's Late Delivery Excuse": a tiny,
deterministic Python program that writes one line — the excuse Santa gives
at the door for a late Christmas delivery — to `/output/entry.txt`.

The line blames the house's own doorbell for making Santa pass a
"prove you're not a robot" check, sleigh-clicking included. It is written
in Santa's own frazzled voice, lands its twist in a single sweep, and stays
well inside the bounty's 140-character gate.

## Run

Requires Python 3.13 (standard library only, no network):

```sh
python3 main.py
cat /output/entry.txt
```

Set `MAKEFUN_OUTPUT_DIR` to write `entry.txt` somewhere else, for example
when testing locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Running the program again produces byte-identical output.
