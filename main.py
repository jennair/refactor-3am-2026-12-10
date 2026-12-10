"""Entry writer for The 3 A.M. Refactor Commit Message (make.fun).

Writes the approved one-line 3 a.m. refactor commit message to <OUTPUT_DIR>/entry.txt.
Output: 108 characters, one sentence, staging deleted, QA reacts at 9 a.m.
"""

import os
from pathlib import Path

ENTRY = "At 03:22 I deleted staging to save money — production is now our test environment and QA found out at 9 a.m."

def main():
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
