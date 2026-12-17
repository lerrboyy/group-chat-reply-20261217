#!/usr/bin/env python3
"""Write one message that ends a heated group chat cold.

The mechanism: make the next message itself expensive. Whoever types next
volunteers for Christmas hosting, the turkey bill, and reading the whole
thread aloud to Grandma -- so silence becomes everyone's safest move and
the argument ends regardless of what it was about.
"""

import os
import shutil

ENTRY = (
    "Official ruling: whoever types next volunteers to host Christmas, "
    "pay for the turkey, and read this whole thread aloud to Grandma."
)

MAX_WORDS = 25
MAX_CHARS = 280


def validate(text):
    words = text.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"entry must be 1-{MAX_WORDS} words, got {len(words)}")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single message on one line")
    text.encode("utf-8")  # must be UTF-8 encodable
    return text


def main():
    text = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    # Clear the output directory's contents only, never the directory itself:
    # in the grader /output is a mount point and removing it fails.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    # Atomic write of the exact message (no trailing newline): the judge
    # reads entry.txt verbatim, and a partial file must never be graded.
    tmp_path = os.path.join(output_dir, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, os.path.join(output_dir, "entry.txt"))
    print(f"wrote entry.txt: {len(text.split())} words, {len(text)} chars")


if __name__ == "__main__":
    main()
