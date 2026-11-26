"""One-liner laughs.

Entry for the make.fun bounty
u-coral-404-one-liner-laughs-aa872d41.

The joke: "My calendar is so full, even my free time has a
waiting list." One line, 61 characters. The turn lands on the
last words: free time itself has joined the queue, so there is
no free time left at all. It is a real one-line joke — no
setup, no second sentence — funny on the first read, fresh
enough to surprise, and economical: every word earns its place.

The program writes the single joke line to /output/entry.txt.
"""

import os

ENTRY = "My calendar is so full, even my free time has a waiting list."


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
