"""Write the birthday-card forgery entry line for the grader."""

import os

LINE = (
    "3:04, Maya. Empty on your desk since 11:14; at 2:21 you took $20 from "
    "Priya's birthday card inside me and signed Priya's name. Refill me or I "
    "tell Priya."
)


def main():
    # Forgery receipt stays inside the 130-155 byte band.
    assert 130 <= len(LINE.encode()) + 1 <= 155
    assert LINE.endswith("tell Priya.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
