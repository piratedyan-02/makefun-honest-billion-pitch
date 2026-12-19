#!/usr/bin/env python3
"""Entry for make.fun bounty u-bryanphan-the-brutally-honest-one-line-startup-pitch-63d8d9e1.

Writes one brutally honest single-sentence startup pitch (133/160 chars)
to /output/entry.txt. Deterministic: same bytes every run.
"""
import os
from pathlib import Path

LINE = "We sell AI agents that automate your job so badly you hire two people to supervise them — then we count that headcount as our growth."

def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
