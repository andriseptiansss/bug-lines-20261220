#!/usr/bin/env python3
"""Writes one self-incriminating bug-report subject line to /output/entry.txt."""

import os

LINE = (
    "Bug: app deleted all 214 of my photos right after I tapped "
    "'delete all 214 photos' and meant only the blurry ones"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
