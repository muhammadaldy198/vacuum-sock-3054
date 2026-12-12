# SPDX-License-Identifier: MIT
"""Place the sock line where the grader expects its single row."""

from pathlib import Path

ENTRY = Path("/output/entry.txt")
TEXT = "VACUUM_COMPLETE: the robot vacuum finished the hallway wearing your left sock."


def save_entry(destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(TEXT + "\n", encoding="utf-8")


def main():
    save_entry(ENTRY)


if __name__ == "__main__":
    main()
