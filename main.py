# SPDX-License-Identifier: MIT
"""Deliver the single contest line to the grader's output slot."""

import os

# One sentence, one deadpan code, funniest word last. The checker in
# test_main.py pins this exact string and the shape around it.
LINE_TO_WRITE = "VACUUM_COMPLETE: the robot vacuum finished the hallway wearing your left sock."


def deposit(path):
    """Write the line plus its terminating newline, creating parent folders."""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(LINE_TO_WRITE + "\n")


def main() -> None:
    # /output is shared on this machine; overwrite deterministically so the
    # file always holds exactly this program's line, in one terminated row.
    deposit("/output/entry.txt")


if __name__ == "__main__":
    main()
