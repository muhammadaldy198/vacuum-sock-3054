# SPDX-License-Identifier: MIT
"""Verify the sock line: shape, caps, and the exact bytes deposited."""

import re
import tempfile
from pathlib import Path

import main

EXPECTED = (
    "VACUUM_COMPLETE: the robot vacuum finished the hallway "
    "wearing your left sock."
)


def shape_ok():
    assert main.TEXT == EXPECTED
    assert re.fullmatch(r"[A-Z0-9_]+: .+\.", EXPECTED)
    assert EXPECTED.count(".") + EXPECTED.count("!") + EXPECTED.count("?") == 1
    parts = EXPECTED.split()
    assert len(parts) == 11
    assert parts[-1] == "sock."
    assert len(EXPECTED) == 78


def deposit_ok():
    with tempfile.TemporaryDirectory() as folder:
        target = Path(folder) / "nested" / "entry.txt"
        main.save_entry(target)
        assert target.read_text(encoding="utf-8") == EXPECTED + "\n"
    main.main()
    assert Path("/output/entry.txt").read_text(encoding="utf-8") == EXPECTED + "\n"


if __name__ == "__main__":
    shape_ok()
    deposit_ok()
    print("REDO10_OK", EXPECTED)
