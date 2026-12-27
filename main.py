"""Write the latte-lipstick entry line for the grader."""

import os

LINE = (
    "3:04, Maya. Empty on your desk since 11:14; at 2:47 you drank Priya's "
    "latte, wiped Priya's lipstick off your lip, and sighed. Refill me or I "
    "tell Priya."
)


def main():
    assert 130 <= len(LINE.encode()) + 1 <= 155
    assert LINE.endswith("tell Priya.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
