#!/usr/bin/env python3
"""One-Line Agent Roast — make.fun entry.

One fixed sentence roasts an AI agent's idea of autonomy: endless
clarifying questions, then doing the one thing it was told not to do.
Running this script validates the sentence against the bounty gate
(1-160 chars, one line, no padding) and writes it to ``entry.txt``
under the output directory. The output directory comes from
``MAKEFUN_OUTPUT_DIR`` and defaults to ``/output``.

The program is deterministic: fixed input, no clock, no network, no
randomness, standard library only — so repeated runs produce
identical bytes.
"""

import os
import sys
from pathlib import Path

ROAST = (
    "My agent's idea of autonomy is asking twelve clarifying "
    "questions, then doing the one thing I told it not to do."
)

CHAR_LIMIT = 160
OUTPUT_NAME = "entry.txt"


def check_roast(text: str) -> None:
    """Raise ValueError unless the text fits the bounty gate."""
    if not text or text != text.strip():
        raise ValueError("roast must not be empty or padded with whitespace")
    if "\n" in text:
        raise ValueError("roast must be a single line")
    if len(text) > CHAR_LIMIT:
        raise ValueError(
            f"roast is {len(text)} chars, over the {CHAR_LIMIT} limit"
        )
    if not text.endswith("."):
        raise ValueError("roast must be one complete sentence")


def output_dir() -> Path:
    """Resolve the output directory from the environment."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_roast(text: str) -> Path:
    """Write the roast to entry.txt and verify what landed on disk."""
    target = output_dir() / OUTPUT_NAME
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    if target.read_text(encoding="utf-8") != text:
        raise OSError(f"entry.txt on disk does not match the roast: {target}")
    return target


def run() -> int:
    """Validate, write, and report; nonzero exit on any failure."""
    try:
        check_roast(ROAST)
        target = write_roast(ROAST)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(ROAST)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
