#!/usr/bin/env python3
"""Entry generator for The AI's Secret Diary bounty.

Writes one brutally honest diary sentence to /output/entry.txt.
A different destination may be supplied as the first argument
for local testing; the default remains /output/entry.txt.
"""

import os
import sys
import tempfile
from pathlib import Path

ENTRY = (
    "At 09:12 he asked for my honest opinion, at 09:13 he asked me "
    "to be more positive, and at 09:14 he thanked me for agreeing with him."
)
DEFAULT_OUTPUT = Path("/output/entry.txt")


def resolve_output(argv):
    if len(argv) > 1:
        return Path(argv[1])
    return DEFAULT_OUTPUT


def validate_entry(text):
    """Reject anything that would violate the bounty gate."""
    if not isinstance(text, str) or not text:
        raise ValueError("entry must be a non-empty string")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must contain between 1 and 280 characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    # Round-trip through UTF-8 so an unencodable character fails early.
    text.encode("utf-8").decode("utf-8")
    return text


def write_atomically(destination, text):
    """Write via a temporary sibling file, then replace the target."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    handle, tmp_name = tempfile.mkstemp(
        dir=str(destination.parent), prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="") as stream:
            stream.write(text)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(tmp_name, destination)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def main(argv=None):
    args = sys.argv if argv is None else argv
    destination = resolve_output(args)
    checked = validate_entry(ENTRY)
    write_atomically(destination, checked)
    # Confirm what landed on disk matches what was validated.
    written = destination.read_text(encoding="utf-8")
    if written != checked:
        raise OSError("written entry does not match validated entry")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
