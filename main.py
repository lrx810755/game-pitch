"""make.fun entry: Pitch a Game in One Line.

Writes the one-line game pitch to entry.txt.
"""

import os
from pathlib import Path

# One line pitching an original game idea to a publisher.
# One line, 140 characters, within the 1-140 character limit.
# Entry is 140 chars of a 140-char limit; entry.txt has no trailing newline.
# Verified 2026-12-02: run exits 0, entry.txt byte-exact, no trailing newline.
LINE = "In 'Shelf Life', you play a librarian whose overdue books rewrite themselves overnight — shelve the right story before it eats the next one."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
