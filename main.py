#!/usr/bin/env python3
"""Only One of Them Is Coming: one 5 A.M. alarm-clock text.

The line is assembled from three clause parts so the setup,
the turn, and the punch stay readable as separate beats.
"""

import os
import stat
from pathlib import Path

# Three beats: the ready gym bag, the dressed excuses, the choice.
OPENING = "5:00 A.M. Your gym bag is by the door"
TURN = "your excuses are already dressed"
PUNCH = "and only one of them is coming with us."


def compose_line() -> str:
    """Join the three beats into one finished text message."""
    return f"{OPENING}, {TURN}, {PUNCH}"


def validate(line: str) -> None:
    """Reject anything that is not one clean, finished line."""
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing space")
    if not line:
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 280:
        raise ValueError("entry must be between 1 and 280 characters")
    if not line.endswith("."):
        raise ValueError("entry must end with a period")


def write_entry(line: str, destination: Path) -> None:
    """Write the line as UTF-8 with predictable permissions."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line, encoding="utf-8")
    os.chmod(destination, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


def main() -> None:
    line = compose_line()
    validate(line)
    # ENTRY_OUTPUT lets local tests avoid touching /output.
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    write_entry(line, target)
    print(line)
    print(f"{len(line)} characters -> {target}")


if __name__ == "__main__":
    main()
