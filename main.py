#!/usr/bin/env python3
"""Write one line describing the author's cat.

Orange, round, and convinced the 4 a.m. hallway sprint is a job: he
clocks in by stepping on the owner's face, clocks out on the warm
laptop, and has never once paid rent. One exact detail only this cat
has, plus looks, behaviour and mischief in a single line.
"""
import os

ENTRY = "Orange, round, and convinced the 4 a.m. hallway sprint is a job: he clocks in by stepping on my face, clocks out on the warm laptop, and has never once paid rent."

# The entry is one line, exactly 162 characters, with no trailing newline.
# One exact detail (the 4 a.m. hallway sprint as a "job" with clocking in
# and out), plus looks, behaviour and the crime of never paying rent.
# Gate (kit competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 200 characters, not only white space.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
