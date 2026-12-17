# SPDX-License-Identifier: MIT
"""Write one grandma-proof sentence about a modern job to /output/entry.txt."""

import os
from pathlib import Path

# 21 words, one sentence: the job is named, the mechanism is counting
# clicks to learn why people buy, and the exact split (3 buyers against
# 9,997 onlookers out of 10,000) carries the joke.
LINE = (
    "Grandma, I'm a data analyst: I count 10,000 shoppers' clicks "
    "to learn why 3 bought socks and 9,997 just judged them."
)


def output_path() -> Path:
    """Resolve the output file from the environment, never the cwd."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def check_line(line: str) -> None:
    """Fail loudly rather than ship a line the gate would refuse."""
    words = line.split()
    if not 1 <= len(words) <= 25:
        raise ValueError(f"line must be 1-25 words, got {len(words)}")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(line)}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")


def main() -> None:
    check_line(LINE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    # The collector reads outputs as a different user than the program.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
