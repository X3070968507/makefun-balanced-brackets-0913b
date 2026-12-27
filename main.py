#!/usr/bin/env python3
"""Balanced brackets checker.

Reads every ``/input/<id>.in`` file and writes ``/output/<id>.out`` with one
lowercase ``true``/``false`` verdict per input line, in order.

Only the six bracket bytes ``( ) [ ] { }`` count; every other byte is
ignored. Lines are split on LF bytes only, so bytes such as CR, VT, FF,
NUL, a UTF-8 BOM, quotes, backslashes, angle brackets, lookalike Unicode
brackets and U+2028 never create a line break and never affect a verdict.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"

OPEN_TO_CLOSE = {40: 41, 91: 93, 123: 125}  # ( -> )   [ -> ]   { -> }

# Every byte that is not one of the six brackets. Deleting these with
# bytes.translate keeps the filtering in C, so junk-heavy lines (long
# prose, BOM/NUL bytes, lookalike Unicode) cost almost nothing and the
# Python-level stack scan only ever sees bracket bytes.
NON_BRACKETS = bytes(b for b in range(256) if b not in b"()[]{}")


def is_balanced(line: bytes) -> bool:
    """Return True when the brackets in *line* nest properly.

    Iterative stack scan, so arbitrarily deep nesting (far beyond the
    interpreter recursion limit) is fine. A mismatched or unmatched
    closer fails the line immediately.
    """
    brackets = line.translate(None, NON_BRACKETS)
    if len(brackets) % 2:
        return False
    if len(brackets) > 128 and (
        brackets.count(40) != brackets.count(41)
        or brackets.count(91) != brackets.count(93)
        or brackets.count(123) != brackets.count(125)
    ):
        # Long line whose opener/closer counts already disagree can
        # never balance; the C-level counts are cheaper than a scan.
        return False
    stack = []
    append = stack.append
    pop = stack.pop
    for byte in brackets:
        closer = OPEN_TO_CLOSE.get(byte)
        if closer is not None:
            append(closer)
        elif not stack or pop() != byte:
            return False
    return not stack


def split_lines(data: bytes) -> list:
    """Split raw file bytes into lines on LF only.

    Every line is LF-terminated, including the last, so splitting leaves
    exactly one trailing empty piece which is dropped. An empty file has
    no lines; a file ending in two LFs ends with a real empty last line.
    """
    if not data:
        return []
    lines = data.split(b"\n")
    if lines[-1] == b"":
        lines.pop()
    return lines


def process(data: bytes) -> bytes:
    """Map raw input bytes to the exact output bytes."""
    check = is_balanced
    verdicts = [
        b"true\n" if check(line) else b"false\n" for line in split_lines(data)
    ]
    return b"".join(verdicts)


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name in sorted(os.listdir(INPUT_DIR)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(INPUT_DIR, name), "rb") as handle:
            data = handle.read()
        result = process(data)
        out_name = name[: -len(".in")] + ".out"
        with open(os.path.join(OUTPUT_DIR, out_name), "wb") as handle:
            handle.write(result)


if __name__ == "__main__":
    main()
