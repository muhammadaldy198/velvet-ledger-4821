"""Write the single entry line for the grader."""

import os

LINE = (
    "3:04, Maya. Empty on your desk since 11:14; at 2:21 you decaf-swapped "
    "Greg and winked at me instead of refilling me. Refill me or I tell Greg."
)


def main():
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
