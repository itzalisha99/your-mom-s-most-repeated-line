#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun bounty entry.

Writes ONE line to /output/entry.txt: the sentence my mom has repeated
ten thousand times, word for word the way she says it at the dinner table.

The line packs the whole mom into one breath: the dinner-table order
(finish your bhaat, the fish curry is getting cold), the phone, and the
exams. One exact detail — bhaat and fish curry — that only a Bangladeshi
mom's line could carry. No generic "moms are caring" line can match it.

Deterministic: no clock, no randomness, no network. The same bytes on
every run.
"""

import os

LINE = "Finish your bhaat, the fish curry's getting cold \u2014 and put that phone down, your exams won't pass themselves."


def output_path():
    """Where the entry goes: the grader's /output, or MAKEFUN_OUTPUT_DIR locally."""
    return os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def validate(text):
    """Mirror the bounty gate: 1-200 UTF-8 chars, one line, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    return True


def verify_written(path):
    """Read back what was written and prove it is byte-identical to LINE."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("written entry differs from LINE")
    validate(written)
    return True


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    validate(LINE)
    verify_written(path)


if __name__ == "__main__":
    main()
