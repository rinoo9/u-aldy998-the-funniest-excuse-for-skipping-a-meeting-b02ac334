#!/usr/bin/env python3
"""Write the funniest excuse for skipping a meeting to /output/entry.txt."""

import os

# The joke is a deadpan excuse in two beats: a plausible setup (a clash with a
# dentist appointment) and a punchline that confesses the clash was deliberate.
SETUP = "Sorry, I can't make the meeting \u2014 I accidentally scheduled a dentist appointment at the same time."
PUNCHLINE = " On purpose."


def build_entry() -> str:
    """Assemble the excuse from its setup and its punchline."""
    return SETUP + PUNCHLINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
