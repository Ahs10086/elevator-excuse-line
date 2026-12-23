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


MIN_CHARS: int = 1
MAX_CHARS: int = 160


def validate(line: str) -> None:
    """Check the line against the gate before anything is written."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, gate is {MIN_CHARS}-{MAX_CHARS}"
        )
    if not line.strip():
        raise ValueError("line is only white space")
    _check_single_line(line)
    line.encode("utf-8")  # must be encodable as UTF-8 for the gate


def _check_single_line(candidate: str) -> None:
    """Reject embedded line breaks and padded edges in the entry."""
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("entry must be exactly one line")
    if candidate != candidate.strip():
        raise ValueError("line has leading or trailing white space")


def main() -> None:
    """Validate the excuse, write it out, and verify the bytes on disk."""
    validate(LINE)
    output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_directory, exist_ok=True)
    try:
        os.chmod(output_directory, 0o755)
    except OSError:
        pass
    entry_path = os.path.join(output_directory, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(entry_path, 0o644)
    with open(entry_path, "rb") as handle:
        read_back_bytes = handle.read()
    if read_back_bytes != LINE.encode("utf-8"):
        raise ValueError("read-back bytes differ from the line written")
    print(f"wrote {len(LINE)} characters to {entry_path}: {LINE}")


if __name__ == "__main__":
    main()
