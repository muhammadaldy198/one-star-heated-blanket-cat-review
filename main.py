#!/usr/bin/env python3
"""Write the cat's one-line review of its human."""

from pathlib import Path

ENTRY = 'One star: my heated blanket has a job, a phone, and the nerve to call my 3 a.m. inspection "zoomies."'
# The blanket keeps filing my night patrol under the wrong name.


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
