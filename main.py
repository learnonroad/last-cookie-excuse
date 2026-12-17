"""Entry for make.fun bounty: Last Cookie Excuse: A One-Line Comedy Bout.

Writes one funny line (at most 120 characters) excusing the eating of the
last Christmas cookie to entry.txt in the output directory.
"""

import os
from pathlib import Path

OPENING_DENIAL = "I didn't eat the last cookie; "
HEROIC_REFRAME = "I heroically removed a crumb hazard "
REINDEER_PAYOFF = "before Santa's reindeer slipped on it."

PARTS = (OPENING_DENIAL, HEROIC_REFRAME, REINDEER_PAYOFF)


def build_entry_text() -> str:
    """Assemble the one-line excuse from its three named beats."""
    return "".join(PARTS)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
