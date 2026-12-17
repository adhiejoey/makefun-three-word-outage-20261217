#!/usr/bin/env python3
"""Best Margin Ever: a production-outage joke in exactly three words.

Stdlib only. The whole entry is the three-word line below.
"""
import os
from pathlib import Path

# Three words total. Finance noticed before engineering did.
ENTRY = "Outage improved margins.\n"


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def main() -> None:
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")
    assert len(ENTRY) <= 140
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
