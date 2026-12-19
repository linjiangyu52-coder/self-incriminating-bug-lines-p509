"""Entry for Self-Incriminating Bug Lines: The Long Comedy Jam.

The program writes exactly one bug-report subject line to
/output/entry.txt. The reporter set a 7 p.m. alarm, labelled it as a
morning wake-up call, and then blamed the alarm for believing the
clock instead of the label.
"""

import os
import sys

LINE = (
    "Bug: alarm didn't go off at 7 a.m. because I set it for 7 p.m., "
    "named it 'WAKE UP!!!', and trusted the name"
)
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def check_length(line):
    """The gate accepts 1 to 200 UTF-8 characters."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters")
    if not line.strip():
        raise ValueError("line is only whitespace")


def check_single_line(line):
    """A subject line must stay on one line with tidy spacing."""
    if "\n" in line or "\r" in line:
        raise ValueError("line contains a line break")
    if "  " in line:
        raise ValueError("line contains a doubled space")
    if line != line.strip():
        raise ValueError("line has leading or trailing space")


def check_self_incriminating(line):
    """Keep the blunder, and the reporter's misplaced trust, in view."""
    for marker in ("Bug:", "7 a.m.", "7 p.m.", "WAKE UP", "trusted"):
        if marker not in line:
            raise ValueError(f"missing marker: {marker}")


def validate(line):
    check_length(line)
    check_single_line(line)
    check_self_incriminating(line)
    return line


def write_entry(line, path=OUTPUT_PATH):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


def main():
    line = validate(LINE)
    write_entry(line)
    print(line)
    print(f"{len(line)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
