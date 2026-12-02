"""Late Again: Funniest One-Line Excuse.

Writes one line (111 characters) to /output/entry.txt.
Python standard library only, fully deterministic.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 the office badge reader promoted me to visitor, "
    "so security gave me the full new-starter tour."
)


def validate_round_trip(path: str) -> None:
    """Read entry.txt back and check the competition gate.

    Gate: UTF-8 text, 1-159 characters, a single line, not only whitespace.
    Raises ValueError on any failure so a bad output can never pass silently.
    """
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in text.rstrip("\n") or "\r" in text:
        raise ValueError("entry must be a single line")
    text = text.rstrip("\n")
    if not 1 <= len(text) <= 159:
        raise ValueError(f"entry is {len(text)} characters, must be 1-159")
    if text != ENTRY:
        raise ValueError("entry on disk does not match the chosen line")


def main() -> None:
    out_dir = "/output"
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    validate_round_trip(path)


if __name__ == "__main__":
    main()
