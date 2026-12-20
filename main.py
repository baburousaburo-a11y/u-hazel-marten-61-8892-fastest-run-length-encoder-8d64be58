# SPDX-License-Identifier: MIT
"""Fastest run-length encoder for one line of lowercase letters.

Strategy, tuned for least CPU time in pure Python:

  * Only runs of length two or more are found with a regex, in C.
    Everything between two such runs is a stretch of single letters,
    and a stretch of singles encodes by interleaving the letters with
    '1' bytes through bytearray slice assignment, also in C -- so
    random or alternating input, where almost every run is a single,
    never pays a Python-level loop per letter.
  * A long run formats as letter + decimal count; the formatted bytes
    for a (letter, count) pair are cached, since generated inputs
    repeat the same run lengths constantly.
  * The pieces are joined once, in C, and written as one line.
"""
import os
import re

LONG_RUN = re.compile(rb"(.)\1+", re.S)
_cache = {}


def singles(segment):
    """Encode a stretch with no repeated neighbour: a1b1c1..."""
    out = bytearray(2 * len(segment))
    out[0::2] = segment
    out[1::2] = b"1" * len(segment)
    return bytes(out)


def encode(data):
    """Run-length encode lowercase letters: aaabbc -> a3b2c1."""
    pieces = []
    append = pieces.append
    cache = _cache
    pos = 0
    for match in LONG_RUN.finditer(data):
        start, end = match.span()
        if start > pos:
            append(singles(data[pos:start]))
        letter = data[start]
        count = end - start
        # One int key hashes faster than a tuple; count <= 900,000.
        key = letter * 1000000 + count
        piece = cache.get(key)
        if piece is None:
            piece = bytes((letter,)) + str(count).encode()
            cache[key] = piece
        append(piece)
        pos = end
    if pos < len(data):
        append(singles(data[pos:]))
    return b"".join(pieces)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read().strip()
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as fh:
            fh.write(encode(data) + b"\n")
    else:
        import sys

        data = sys.stdin.buffer.read().strip()
        sys.stdout.buffer.write(encode(data) + b"\n")


if __name__ == "__main__":
    main()
