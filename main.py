"""Late Again: Funniest One-Line Excuse.

Writes the winning one-liner to /output/entry.txt and prints it.

The joke turns a dead alarm clock into a resigning employee: the
narrator shows up late only to hand in the clock's resignation.
"""

import os

LINE = "My alarm clock quit this morning \u2014 I am only here to file its resignation letter."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
