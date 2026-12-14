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

# Recipe arithmetic stated in entry.txt: 19 mL carrier plus 1 mL fragrance
# (0.2 mL May rose and 0.1 mL for each of the other eight notes) makes
# 20 mL at 5%, with rose at 1% and every other scent at 0.5%.
MAX_ENTRY_CHARS = 1200
CARRIER_ML = 19.0
ROSE_ML = 0.2
OTHER_NOTE_ML = 0.1
OTHER_NOTE_COUNT = len(REQUIRED_NOTES) - 1  # every note except May rose
TOTAL_ML = 20.0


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

    if len(text) > MAX_ENTRY_CHARS:
        raise SystemExit(
            f"entry.txt is {len(text)} characters, over the {MAX_ENTRY_CHARS} limit"
        )

    # The amounts named in the entry must add up to the stated dilution.
    fragrance_ml = ROSE_ML + OTHER_NOTE_ML * OTHER_NOTE_COUNT
    if abs(CARRIER_ML + fragrance_ml - TOTAL_ML) > 1e-9:
        raise SystemExit("carrier plus fragrance does not total 20 mL")
    if abs(fragrance_ml / TOTAL_ML - 0.05) > 1e-9:
        raise SystemExit("fragrance is not 5% of the finished 20 mL")
    if abs(ROSE_ML / TOTAL_ML - 0.01) > 1e-9:
        raise SystemExit("May rose is not 1% of the finished 20 mL")
    if abs(OTHER_NOTE_ML / TOTAL_ML - 0.005) > 1e-9:
        raise SystemExit("each other scent is not 0.5% of the finished 20 mL")
    for amount in ("19 mL of jojoba", "0.2 May rose", "1 mL fragrance in 20 mL"):
        if amount not in text:
            raise SystemExit(f"entry.txt is missing the stated amount: {amount}")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(text, encoding="utf-8")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(text, end="" if text.endswith("\n") else "\n")


if __name__ == "__main__":
    main()
