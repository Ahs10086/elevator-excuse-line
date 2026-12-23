#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Elevator Gave for Stopping
Between Floors — entry program.

Writes one funny sentence, spoken by an elevator in the first
person, to /output/entry.txt. The gate accepts UTF-8 text of 1 to
160 characters, not only white space.

The excuse is petty revenge, not a breakdown: the elevator has
paused between floors 9 and 10 because its least favorite
passenger — the man who rides one floor and sighs at the stairs —
is aboard, and it is giving him the full waiting experience.
The concrete floors and passenger set it up; the punchline lands
in the back half.
"""
import os

LINE = (
    "Sorry, we're paused between 9 and 10 because the man who "
    "rides one floor and sighs at the stairs is aboard, so I'm "
    "giving him the full waiting experience."
)


MAX_CHARS = 160


def validate(line):
    """Check the line against the gate before anything is written."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, gate is 1-{MAX_CHARS}")
    if not line.strip():
        raise ValueError("line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("line has leading or trailing white space")
    line.encode("utf-8")  # must be encodable as UTF-8 for the gate


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        back = f.read()
    if back != LINE.encode("utf-8"):
        raise ValueError("read-back bytes differ from the line written")
    print(f"wrote {len(LINE)} characters to {path}: {LINE}")


if __name__ == "__main__":
    main()
