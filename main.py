"""Write the single entry line for the grader."""

import os

LINE = (
    "3:02, Greg. Empty since 11:09, but at 2:47 you drank from the intern's "
    "mug and sighed. Refill me or I tell her whose lips."
)


def main():
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
