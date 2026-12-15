"""The Honest Excuse.

Writes one line to /output/entry.txt: the excuse given to a boss for
missing a deadline, honest enough that it might actually work.
"""

import os

LINE = (
    "Sorry, boss—I missed it: I opened the file daily, felt briefly "
    "responsible, and closed it before that became work."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def check_line(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")


def main() -> None:
    check_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
