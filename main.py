#!/usr/bin/env python3
"""Late Line, Big Laugh entry.

Writes one short line: a funny excuse for being late to work.
The grader reads /output/entry.txt; locally the line lands in ./entry.txt.
"""

import os

LINE = "I set five alarms; overnight they unionized and negotiated a later start."

MAX_CHARS = 140


def checked(line):
    text = line.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry line must be 1-140 characters")
    return text


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "entry.txt"


def main():
    text = checked(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
