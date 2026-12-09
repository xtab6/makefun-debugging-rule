#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun program/v1 entry.

Writes one debugging rule (one sentence, 1-200 characters) to
/output/entry.txt and self-verifies the gate on every run.

The rule: never trust the exception message on top. Wrapped exceptions
hide the real failure at the bottom of the cause chain, so the move is
to print the whole chain of causes before debugging anything.
"""

import os
import sys

RULE = (
    "Never debug the top exception: print the chain of causes \u2014 "
    "the message you see is usually a wrapper, and the real failure "
    "hides at the bottom."
)

MAX_CHARS = 200


def output_dir() -> str:
    """Grader mounts the output folder at /output; local grading may
    redirect it through MAKEFUN_OUTPUT_DIR."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    text = RULE
    # Gate, enforced in code on every run: UTF-8 text of 1-200 chars,
    # not only whitespace, exactly one sentence.
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"gate FAIL: {len(text)} chars (need 1-{MAX_CHARS})",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("gate FAIL: only whitespace", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("gate FAIL: not exactly one sentence", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate FAIL: rule must be a single line", file=sys.stderr)
        return 1
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents of the output folder, never the folder
    # itself: the grader mounts that folder and removing it fails.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.unlink(path)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    # Read back and re-verify exactly what was written.
    with open(entry_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != text:
        print("gate FAIL: read-back mismatch", file=sys.stderr)
        return 1
    print(f"rule ({len(text)} chars): {text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
