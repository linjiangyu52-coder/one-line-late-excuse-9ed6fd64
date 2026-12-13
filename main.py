"""Write one line to /output/entry.txt: an excuse for being late.

The gate wants UTF-8 text of 1 to 200 characters on a single line,
so the line is checked before it is written out.
"""

import os

LINE = (
    "Sorry I'm late: three of us heard the office microwave beep at 8:57, "
    "none of us claimed the lunch, and we stood there until it beeped "
    "again at 9:31, disappointed in all of us."
)

OUTPUT_PATH = "/output/entry.txt"


def check(line: str) -> str:
    """Return the line if it fits the one-line gate, else raise."""
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"the excuse is {len(line)} characters, gate is 1-200")
    if not line.strip():
        raise ValueError("the excuse must not be only white space")
    return line


def main() -> None:
    line = check(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
