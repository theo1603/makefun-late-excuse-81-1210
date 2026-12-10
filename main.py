#!/usr/bin/env python3
"""Write exactly one line: the funniest excuse for being late."""

import os

LINE = "Sorry I'm late — I got ready 40 minutes early, sat down on the couch to celebrate, and woke up drooling in my shoes."


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line must be 1-120 characters, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    LINE.encode("utf-8")  # must be valid UTF-8

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")

    print(LINE)
    print(f"{len(LINE)} characters -> {path}")


if __name__ == "__main__":
    main()
