"""The GPS Has No Idea Where You Are.

Writes exactly one joke -- a single line of dialogue in the voice
of a GPS unit speaking to a driver who is completely lost -- to
/output/entry.txt.

Python standard library only. No network access. Deterministic:
the same line is written on every run.
"""

import os

# One original line, spoken by the GPS itself: the calm, chirpy
# navigation voice, confidently directing the driver onto a road
# that may not exist, while quietly admitting it has no idea
# where they actually are.
JOKE = (
    "In 500 feet, turn left onto a road that definitely exists, "
    "then continue straight for four miles while I quietly work "
    "out where we actually are."
)


def main() -> None:
    """Write the single joke line to /output/entry.txt."""
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")


if __name__ == "__main__":
    main()
