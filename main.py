#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Hand the finished front page to the grader.

The picture for Thursday 3 December 2026 is already drawn and stored
next to this file as entry.png: the grading sandbox has no network and
no fonts, so the drawing step cannot run there. This program only
checks that the picture is inside the bounty's size limit and copies
it to the place the grader reads, /output/entry.png. The output
directory can be changed with MAKEFUN_OUTPUT_DIR for a local run.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

MAX_BYTES = 1024 * 1024


def publish_image() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        print("entry.png is not in the repository", file=sys.stderr)
        return 1
    size = source.stat().st_size
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB limit",
              file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    print(f"wrote {target} ({size} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(publish_image())
