#!/usr/bin/env python3
"""Write the funniest excuse for skipping a meeting to /output/entry.txt."""

import os

ENTRY = "Sorry, I can't make the meeting \u2014 I accidentally scheduled a dentist appointment at the same time. On purpose."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
