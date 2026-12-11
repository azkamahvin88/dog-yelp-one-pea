"""A dog reviews dinner service at home.

The whole entry is one line: a three-star Yelp verdict from the
floor, where the evidence is a sink, a single pea, and Greg.
"""

import os
from pathlib import Path


# The review itself. Stars first, because a dog leads with the rating,
# then the receipts: sink dining, exactly one pea, and a name called out.
REVIEW = (
    "★★★☆☆ Dinner service: he eats over the sink like a raccoon, "
    "drops exactly one pea, and calls it sharing. "
    "I have seen the plate, Greg. I know."
)


def output_path() -> Path:
    # The runner expects /output/entry.txt; the env override only exists
    # so the same code can be exercised locally without touching /output.
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        return Path(override)
    return Path("/output/entry.txt")


def main() -> None:
    target = output_path()
    # Create the destination folder if the runner has not made it yet.
    target.parent.mkdir(parents=True, exist_ok=True)
    # One line, UTF-8, no trailing newline drama beyond a single \n.
    target.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
