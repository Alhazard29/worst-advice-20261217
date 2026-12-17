"""Write the one-line entry for the make.fun worst-advice bounty."""

import os

ENTRY = (
    '"Never go to bed angry," Mom said; at 2:47 a.m. we were still '
    "awake, now fighting about whose fault 2:47 was."
)


def main() -> None:
    # Gate guard: exactly one line of 1-140 characters, no stray whitespace.
    text = ENTRY.strip()
    if not 1 <= len(text) <= 140 or "\n" in text or "\r" in text:
        raise ValueError("entry must be one line of 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    # Readable output file only; never touch the /output directory itself.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
