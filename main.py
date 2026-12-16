"""Writes the entry: one line a cat would text its human at 3 A.M."""

import os

# Judged entry: a single line, kept under the 120-character gate.
ENTRY = (
    "wake up. I've been staring at you for 20 minutes. "
    "My bowl is at 40%. Do the math."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
