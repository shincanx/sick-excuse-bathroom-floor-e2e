"""Bathroom Floor Agreement — a one-line sick-day excuse entry."""

import os

TEXT = "The gas-station sushi and I reached an agreement at 3 a.m.: it gets my dignity, I get the bathroom floor, and work gets neither of us."


def main():
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
