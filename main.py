"""Alarm clock after the fifth snooze: write its text to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Snooze #5, 6:47. I've screamed 45 unpaid minutes at your blanket "
    "since your 11:58 'one snooze only.' The coffee maker and I strike at 7."
)


OUTPUT_NAME = "entry.txt"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / OUTPUT_NAME).write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
