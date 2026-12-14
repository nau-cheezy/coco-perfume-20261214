#!/usr/bin/env python3
"""Emit the perfume recipe entry after checking its required parts."""

import os
import stat
from pathlib import Path

REQUIRED_NOTES = (
    "Sicilian orange",
    "bergamot",
    "May rose",
    "jasmine",
    "lychee",
    "patchouli",
    "vetiver",
    "vanilla",
    "white musk",
)


def main() -> None:
    here = Path(__file__).resolve().parent
    text = (here / "entry.txt").read_text(encoding="utf-8")

    if not text.strip():
        raise SystemExit("entry.txt is empty")

    lowered = text.lower()
    missing = [note for note in REQUIRED_NOTES if note.lower() not in lowered]
    if missing:
        raise SystemExit("entry.txt is missing notes: " + ", ".join(missing))

    if "patch test" not in lowered:
        raise SystemExit("entry.txt is missing the patch test safety note")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(text, encoding="utf-8")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(text, end="" if text.endswith("\n") else "\n")


if __name__ == "__main__":
    main()
