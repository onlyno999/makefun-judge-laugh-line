#!/usr/bin/env python3
"""Make the Judge Laugh in One Line — a one-line make.fun entry.
Writes the entry text to /output/entry.txt (absolute path: the grading
sandbox runs with a read-only checkout, so a relative output dir fails)."""
from pathlib import Path

ENTRY = "My code has no bugs — it just develops unexpected features in production, like a toddler with a marker."

def main() -> None:
    Path("/output").mkdir(exist_ok=True)
    Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)

if __name__ == "__main__":
    main()
