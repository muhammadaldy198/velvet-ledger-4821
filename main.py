"""Rival-offer loyalty-lie entry: speaker receipt, named witness last."""

import os

LINE = (
    "3:12, Maya. Empty on your desk since 11:42; at 2:44 you accepted the "
    "rival's offer on speaker, then told Greg you were loyal. Refill me or "
    "I tell Greg."
)


def main():
    assert len(LINE.encode()) + 1 == 152
    assert "on speaker" in LINE and "loyal" in LINE
    assert LINE.endswith("tell Greg.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
