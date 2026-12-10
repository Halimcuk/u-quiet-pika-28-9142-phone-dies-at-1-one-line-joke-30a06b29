#!/usr/bin/env python3
"""Write one joke line about a phone dying at 1% battery to /output/entry.txt."""

import os

# One line: the phone outlasts its last percent just long enough for the
# narrator to start a reassuring text, then dies mid-word on "char—".
LINE = "At 1%, my phone lasted exactly long enough for me to type \"don't worry, I have char—\""

# The sealed gate requires one line of 1 to 140 UTF-8 characters.
assert 1 <= len(LINE) <= 140 and "\n" not in LINE, "entry line violates the gate"


def main() -> None:
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
