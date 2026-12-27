"""Balanced brackets checker for make.fun.

Reads the single input file in /input and writes one verdict per line
("true" or "false") to the matching file in /output.  Only the six
bracket characters ()[]{} count; every other character is ignored.
A line is balanced when its brackets close in reverse opening order;
the empty line (and any line with no brackets) is balanced.

Lines end at LF only: vertical tab, form feed, U+0085, U+2028 and
U+2029 are ordinary characters inside a line, so the input is handled
as bytes and split on b"\\n" alone, never with splitlines().  Working
in bytes also makes a byte-order mark, NUL bytes and multi-byte UTF-8
characters harmless, because none of their bytes is a bracket byte.

For a local check with no /input file, the program instead reads
standard input and writes the verdicts to standard output.
"""

import os
import sys

# Bytes that are not brackets, deleted from each line at C speed so the
# Python-level stack loop only ever sees bracket bytes.
NON_BRACKETS = bytes(byte for byte in range(256) if byte not in b"()[]{}")
OPENERS = b"([{"
# Closer byte -> the opener byte it must match.
MATCHING_OPENER = {41: 40, 93: 91, 125: 123}


def is_balanced(line):
    """Return True when the brackets on one line (bytes) are balanced."""
    stack = []
    append = stack.append
    pop = stack.pop
    matching = MATCHING_OPENER
    for byte in line.translate(None, NON_BRACKETS):
        if byte in OPENERS:
            append(byte)
        elif not stack or pop() != matching[byte]:
            return False
    return not stack


def solve(data):
    """Return the verdict bytes for a whole input file's bytes."""
    if not data:
        return b""
    lines = data.split(b"\n")
    if lines[-1] == b"":
        # The file ends with an LF, so the split leaves one trailing
        # empty piece that is not a line.  A genuinely empty last line
        # ends with two LFs and survives this single pop.
        lines.pop()
    verdicts = [b"true" if is_balanced(line) else b"false" for line in lines]
    return b"\n".join(verdicts) + b"\n"


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    if os.path.isdir(input_dir):
        names = sorted(name for name in os.listdir(input_dir) if name.endswith(".in"))
    if names:
        name = names[0]
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        os.makedirs(output_dir, exist_ok=True)
        out_path = os.path.join(output_dir, name[:-3] + ".out")
        with open(out_path, "wb") as handle:
            handle.write(solve(data))
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
