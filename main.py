"""Funniest Excuse for Sleeping Through Your Alarm entry for make.fun.

Writes one line to /output/entry.txt as the bounty rules require.
Standard library only, no network, deterministic output.
"""

import os

ENTRY = (
    "I thought it was my neighbor's car alarm, so I lay there judging "
    "them for ten minutes — then fell back asleep feeling superior."
)


def write_entry() -> str:
    """Write to /output/entry.txt, falling back to ./output locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    return path


def main() -> None:
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
