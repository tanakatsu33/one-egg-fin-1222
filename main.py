"""One Egg, One Seriously Upgraded Breakfast — make.fun bounty entry.

Writes the entry line to /output/entry.txt (or to a path given as the
first command-line argument, handy for local testing).
"""

import sys
from pathlib import Path

ENTRY = (
    "Crack one egg into a spoonful of sizzling chili crisp, fry until the "
    "whites frill lacy and crunchy, then slide it onto buttered toast — "
    "fiery, rich, ready in three minutes."
)

DEFAULT_OUTPUT = Path("/output/entry.txt")


def main() -> None:
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUTPUT
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
