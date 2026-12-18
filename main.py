"""One Line: The Fridge at Midnight (variant 3).

Writes a single sentence (well under the 280-character gate) to
/output/entry.txt. The angle is the repeat visit: you already know
exactly what is in there, and you open it anyway hoping the contents
have changed since the last look.
"""

import os
from pathlib import Path

LINE = (
    "Opening the fridge at midnight is like texting an ex: you know "
    "exactly what's in there, you're just hoping something changed."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert LINE.strip()
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
