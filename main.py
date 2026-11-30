"""Write the funniest excuse for skipping a meeting to /output/entry.txt."""

import os

LINE = "Can't make it \u2014 my laptop joined the meeting without me and has been nodding along for twenty minutes."

# The gate requires /output/entry.txt to be UTF-8 text of 1-140 chars.
assert 1 <= len(LINE) <= 140, f"entry line must be 1-140 chars, got {len(LINE)}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
