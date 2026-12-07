#!/usr/bin/env python3
# The funniest doomsday prediction — one line naming the day the world ends, with a short funny reason:
import os

SENTENCE = "The world ends on a Monday, obviously — the universe checked its calendar, saw back-to-back meetings, and decided to call in sick forever."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
