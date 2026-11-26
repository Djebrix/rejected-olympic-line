#!/usr/bin/env python3
"""Rejected Olympic Sports entry: writes one funny single-line sport."""

import os

LINE = "The 100m Queue: athletes sprint to the front of the line, then apologise for arriving first and insist everyone else goes ahead."


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output/entry.txt")
    path = out_dir + "/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
