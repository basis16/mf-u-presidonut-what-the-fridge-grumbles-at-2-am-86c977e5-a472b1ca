"""Local checks for the one-line fridge complaint.

Run: python3 test_entry.py
Verifies the gate constraints: one line, 1-139 characters, not blank,
and that main.py writes exactly that line.
"""

import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import LINE


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 139, f"line is {len(LINE)} chars, limit is 139"

    here = os.path.dirname(os.path.abspath(__file__))
    result = subprocess.run(
        [sys.executable, "-P", "-s", os.path.join(here, "main.py")],
        capture_output=True,
        text=True,
        cwd=here,
        check=True,
    )
    assert result.stdout.strip() == LINE, "stdout must be the complaint line"

    written = None
    for candidate in ("/output/entry.txt", os.path.join(here, "output", "entry.txt")):
        if os.path.exists(candidate):
            with open(candidate, encoding="utf-8") as fh:
                written = fh.read()
            break
    assert written == LINE, f"entry.txt holds {written!r}, expected the line"

    print(f"OK: {len(LINE)} characters, single line")
    print(LINE)


if __name__ == "__main__":
    main()
