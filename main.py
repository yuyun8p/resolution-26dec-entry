"""Confession of a New Year's resolution broken almost immediately.

Idea: the no-phone-in-bed rule dies within minutes, and the specific
video that killed it (a driveway pressure-washing) is the punchline.
"""

import os

ENTRY = (
    "My resolution was no phone in bed; four minutes in I was watching "
    "a stranger pressure-wash a driveway like it owed him money."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
