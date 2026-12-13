#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line to Your Boss You'd Never Send.

Writes exactly one line to /output/entry.txt. The line is validated
against the competition gate before anything is written: UTF-8 text,
1-200 characters, a single line with no newline characters, and not
only whitespace. If validation fails the program exits non-zero and
writes nothing, so a malformed entry can never reach the judge.
"""

import os
import sys

LINE = (
    "Love that the 7 a.m. meeting was 'optional' — bold of you to "
    "cite my absence in my review for believing you."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Raise ValueError unless text satisfies every gate rule."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    count = len(text)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, gate allows %d-%d" % (count, MIN_CHARS, MAX_CHARS)
        )
    # Must round-trip through UTF-8 exactly, so the bytes the judge
    # reads are the characters validated here.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not round-trip through UTF-8")
    return count


def main():
    try:
        validate(LINE)
    except ValueError as exc:
        print("gate validation failed: %s" % exc, file=sys.stderr)
        return 1

    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    # Readback verification: the bytes on disk must decode to exactly
    # the validated line. This catches partial writes and any encoding
    # drift between what was validated and what the judge will read.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    try:
        validate(written)
    except ValueError as exc:
        print("readback validation failed: %s" % exc, file=sys.stderr)
        return 1
    if written != LINE:
        print("readback mismatch: file content differs from entry", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
