#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single-line doomsday prediction (a date plus a short funny
reason) to /output/entry.txt, as the make.fun bounty requires.
Standard library only.

The joke: the world ends on Pi Day, because the one number the
universe runs on finally runs out of digits.
"""

import os

DATE = "March 14, 2031"
REASON = (
    "the world ends on Pi Day, when pi runs out of digits and the "
    "universe, unable to round up, gives up and switches itself off."
)

LINE = f"{DATE}: {REASON}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} chars, must be 1-200")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
