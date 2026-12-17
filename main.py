"""Entry for make.fun bounty: Last Cookie Excuse: A One-Line Comedy Bout.

Writes one funny line (at most 120 characters) excusing the eating of the
last Christmas cookie to entry.txt in the output directory.
"""

import os
from pathlib import Path

DENIAL = "I didn't eat the last cookie; "
HEROIC_CLAIM = "I heroically removed a crumb hazard "
PUNCHLINE = "before Santa's reindeer slipped on it."

ENTRY_TEXT = DENIAL + HEROIC_CLAIM + PUNCHLINE


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
