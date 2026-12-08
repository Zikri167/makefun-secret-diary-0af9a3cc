#!/usr/bin/env python3
"""Write one brutally honest diary line for the make.fun bounty.

The program stores a single sentence observed from the AI's point
of view and emits it to the expected output location. Only the
Python standard library is used.
"""

import os
import sys

SENTENCE = (
    "At 09:12 he asked for my honest opinion, at 09:13 he asked me "
    "to be more positive, and at 09:14 he thanked me for agreeing with him."
)

DEFAULT_DESTINATION = "/output/entry.txt"


def check_sentence(text):
    """Raise ValueError unless text satisfies every bounty rule."""
    if not text:
        raise ValueError("sentence must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("sentence must stay on one line")
    if text != text.strip():
        raise ValueError("sentence must not have surrounding whitespace")
    if "  " in text:
        raise ValueError("sentence must not contain double spaces")
    if not 1 <= len(text) <= 280:
        raise ValueError("sentence length must be between 1 and 280 characters")
    if not text.endswith("."):
        raise ValueError("sentence must end with a full stop")
    body = text[:-1]
    if any(mark in body for mark in ".!?"):
        raise ValueError("sentence must contain exactly one sentence")
    if not text[0].isupper():
        raise ValueError("sentence must start with a capital letter")
    return text


def confirm_written(destination, expected):
    """Read the file back and verify bytes and permissions match."""
    with open(destination, "rb") as handle:
        raw = handle.read()
    decoded = raw.decode("utf-8")
    if decoded != expected:
        raise IOError("read-back content does not match the sentence")
    mode = os.stat(destination).st_mode & 0o777
    if mode != 0o644:
        raise IOError(f"expected file mode 644, found {mode:o}")


def emit(text, destination):
    """Write text directly to destination and make it world-readable."""
    folder = os.path.dirname(os.path.abspath(destination))
    os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(destination, 0o644)
    confirm_written(destination, text)


def main(argv):
    destination = argv[1] if len(argv) > 1 else DEFAULT_DESTINATION
    checked = check_sentence(SENTENCE)
    emit(checked, destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
