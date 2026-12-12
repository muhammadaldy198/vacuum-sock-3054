# SPDX-License-Identifier: MIT
"""Checks: one sentence, leading code, closing pivot, caps respected."""

import os
import re
import tempfile

import main

FINAL = (
    "VACUUM_COMPLETE: the robot vacuum finished the hallway "
    "wearing your left sock."
)


def test_line_shape():
    line = main.LINE_TO_WRITE
    assert line == FINAL, line
    assert re.fullmatch(r"[A-Z0-9_]+: .+\.", line), line
    assert sum(line.count(c) for c in ".!?") == 1, line
    words = line.split()
    assert len(words) <= 25, len(words)
    assert words[-1] == "sock.", words[-1]
    assert 1 <= len(line) <= 180, len(line)
    assert line.strip() == line and line.strip()


def test_deposit_and_main():
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "entry.txt")
        main.deposit(path)
        with open(path, encoding="utf-8") as stream:
            assert stream.read() == FINAL + "\n"
    main.main()
    with open("/output/entry.txt", encoding="utf-8") as stream:
        assert stream.read() == FINAL + "\n"


if __name__ == "__main__":
    test_line_shape()
    test_deposit_and_main()
    print("OK", len(FINAL), "chars,", len(FINAL.split()), "words")
    print("LINE:", FINAL)
