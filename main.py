#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line entry program.

Writes one original sales line to /output/entry.txt.
The line sells something absurd to the person who needs it least:
a blanket to a volcano. Played dead straight, the laugh lands in
the last few words.
"""

import os

ENTRY = "Blanket — $29.99, extra thick, for the volcano that gets cold at night."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print("chars:", len(ENTRY))


if __name__ == "__main__":
    main()
