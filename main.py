#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work -- entry.

Writes one line to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output) and echoes it to stdout.

The brief wants lateness to sound ridiculous and believable
at once, in a line you could say to a manager. Smart-home
gear misidentifying its own owner is a real morning failure
mode; having to vouch for yourself to your own doorbell
turns a security feature into a tiny identity hearing, and
the excuse stays deadpan enough to deliver with a straight
face. It avoids the crowded alarm-clock, traffic, cat and
oversleeping angles entirely.
"""
import os

LINE = (
    "Sorry I'm late — my doorbell camera flagged me as suspicious, "
    "and I had to vouch for myself to leave home."
)
MAX_CHARS = 140


def validate(line: str) -> int:
    assert "\n" not in line
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "doorbell camera" in line  # the believable culprit
    assert line.endswith("leave home.")  # the identity-hearing twist
    return len(line)


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
