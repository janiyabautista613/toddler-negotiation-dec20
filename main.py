"""Toddler's One-Line Negotiation entry.

Writes one funny line (120 characters max) that a toddler says while
negotiating vegetables with a parent, to entry.txt in the output dir.
"""

import os
from pathlib import Path

LINE = "Mama, I licked the carrot so now we're friends, and friends don't eat friends, that's the rule, okay?"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
