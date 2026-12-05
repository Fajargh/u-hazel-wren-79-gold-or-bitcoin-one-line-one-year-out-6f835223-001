"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text to /output/entry.txt answering:
a year from today, will gold or Bitcoin be the better store of value, and why?
"""

import os

ENTRY = (
    "Bitcoin: its fixed 21M supply meets rising ETF demand while gold miners "
    "keep adding ounces \u2014 volatile, but scarcity wins the year."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
