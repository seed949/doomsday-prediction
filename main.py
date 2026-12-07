#!/usr/bin/env python3
"""Write the entry: the funniest one-line prediction of the day the world ends, judged head to head against every other prediction."""
import os

SENTENCE = "The world ends on a Tuesday, because the universe looked at its calendar, saw the most boring day of the week, and decided to cancel everything after it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
