#!/usr/bin/env python3
"""The printer excuse: why it only jams at the deadline."""

import os

ENTRY = "The printer was fine all week; it waited until five minutes before the deadline to jam, because it can smell fear."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
