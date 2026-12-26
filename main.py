"""Write the single entry line for the grader."""

import os

LINE = (
    "3:02, Greg. Empty since 11:09, so the team used me as the ballot box. "
    "You lost 6-1 to the intern. Refill me, then make her coffee."
)


def main():
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
