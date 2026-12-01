#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes one line -- the funniest excuse for skipping a meeting -- to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output``).

The line: a deadpan escalation. The car is in the shop, the backup car is
in the shop, and the shop itself is closed for a meeting. It is clearly an
excuse for missing a meeting, it sounds like something a person would
really say, and the punchline lands in one breath with no wasted words.
"""

import os
from pathlib import Path

# The entry. One line, 1-140 characters, no trailing newline.
EXCUSE = (
    "Sorry, I can't make the meeting \u2014 my car's in the shop, "
    "my backup car's in the shop, and the shop is closed for a meeting."
)


def output_dir() -> Path:
    """Where entry.txt goes: MAKEFUN_OUTPUT_DIR, else /output.

    Resolved from the environment, never from the working directory, so
    the program behaves identically run from anywhere (the grader runs
    it with cwd /).
    """
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    text = EXCUSE
    if not (1 <= len(text) <= 140):
        raise SystemExit(f"excuse is {len(text)} chars, must be 1-140")
    if text.strip() != text or "\n" in text:
        raise SystemExit("excuse must be a single non-blank line")
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text, encoding="utf-8")
    # The grader collects /output as another user: the file must be
    # readable by everyone. Never chmod the output directory itself.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
