"""The most boring object, reviewed in one line.

Entry for the make.fun bounty
u-xvader-the-most-boring-object-reviewed-in-one-line-bd3117c3.

The review: a doormat. The dullest object in the house, and
its dullness is the joke — it gets stepped on ten thousand
times a day and is still the only thing in the house that
says welcome. True, recognisable, the turn comes early and
the last word sharpens it.

The program writes the single review line to /output/entry.txt.
"""

import os

ENTRY = (
    "The doormat gets stepped on ten thousand times a day and "
    "is still the only thing in this house that says welcome."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
