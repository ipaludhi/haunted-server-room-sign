#!/usr/bin/env python3
"""Funniest Sign on a Haunted Server Room Door — make.fun entry.

Writes one funny sign (120 characters at most) to /output/entry.txt.
The entry is a single fixed line: a door sign in IT-notice voice, where the
ghost on call has no ticket, no access, and no intention of leaving.
"""

import os
from pathlib import Path

ENTRY = "NOTICE: The ghost on call tonight has no ticket, no access, and no intention of leaving."


def main() -> None:
    # The grader mounts /output itself: only create it if missing and
    # write into it; never delete or recreate the output directory.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
