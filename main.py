"""Santa's Late Delivery Excuse - make.fun entry.

Writes exactly one line: the excuse Santa gives at the door for a late
Christmas delivery. Python 3.13, stdlib only, no network, deterministic.
"""

import os
from pathlib import Path

EXCUSE = (
    "Ho ho, sorry I'm late — your doorbell made me prove I'm not a robot, "
    "and clicking every sleigh took forty tries."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = Path(OUTPUT_DIR) / "entry.txt"


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
