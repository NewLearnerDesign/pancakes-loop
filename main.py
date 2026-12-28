#!/usr/bin/env python3
"""Write a one-line pancake recipe to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Mix 200g flour,2t baking powder,½t soda,1T sugar,½t salt,"
    "300ml buttermilk,1 egg,2T melted butter,lumpy;rest 10m;"
    "ladle med-hot buttered pan,flip:bubbles pop,edge set,1m;"
    "stack,salt-honey butter each."
)


def output_dir() -> Path:
    configured = os.environ.get("ENTRY_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    directory = output_dir()
    try:
        directory.mkdir(parents=True, exist_ok=True)
    except OSError:
        if os.environ.get("ENTRY_OUTPUT_DIR"):
            raise
        directory = Path("output")
        directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
