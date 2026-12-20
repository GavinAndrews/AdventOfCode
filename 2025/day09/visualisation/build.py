"""Build theater.html: run ../day09.py on the example and on the real input, and inject what
it worked out into template.html: the red tiles, the squashed grid (cut points and which cells
are outside the loop), and the part 2 search, biggest rectangle first, up to the first one
that fits.

Run from anywhere:  python build.py
"""
import base64
import contextlib
import io
import json
import os
import runpy
import shutil
import struct
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
SCRIPT = os.path.join(DAY_DIR, "day09.py")


def solve(input_path):
    """Run day09.py on input_path (it reads input.txt from the current directory)."""
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(input_path, os.path.join(tmp, "input.txt"))
        os.chdir(tmp)
        try:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                ns = runpy.run_path(SCRIPT)
        finally:
            os.chdir(old)
    printed = dict(line.split(": ") for line in out.getvalue().splitlines())
    return ns, [int(printed["Part 1"]), int(printed["Part 2"])]


def dataset(name, input_path):
    ns, answers = solve(input_path)
    red, xs, ys, outside, W, H = (ns[k] for k in ("red", "xs", "ys", "outside", "W", "H"))
    pairs, allowed, area = ns["pairs"], ns["allowed"], ns["area"]
    index = {p: i for i, p in enumerate(red)}

    # The part 2 search: candidates biggest first, up to and including the first that fits.
    k = next(i for i, p in enumerate(pairs) if allowed(*p))
    searched = pairs[: k + 1]
    assert area(*searched[-1]) == answers[1]
    assert area(*pairs[0]) == answers[0]  # the biggest rectangle of all is part 1's answer

    # Cell (i, j) of the squashed grid: 2 = outside, 1 = on the loop, 0 = inside.
    loop = ns["loop"]
    cells = bytes(2 if outside[i][j] else 1 if loop[i][j] else 0 for i in range(H) for j in range(W))
    flat = [index[p] for pair in searched for p in pair]
    print(f"{name}: {len(red)} red tiles, {W} x {H} cells ({sum(c == 2 for c in cells):,} outside), "
          f"{k:,} rectangles rejected before {answers[1]:,}")
    return {
        "name": name,
        "red": red,
        "xs": xs,
        "ys": ys,
        "cells": base64.b64encode(cells).decode(),
        # Pairs of indices into red, two little-endian uint16 per candidate, biggest area first.
        "search": base64.b64encode(struct.pack(f"<{len(flat)}H", *flat)).decode(),
        "answers": answers,
    }


data = {
    "example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
    "input": dataset("input", os.path.join(DAY_DIR, "input.txt")),
}

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "theater.html")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("wrote", out, f"({os.path.getsize(out):,} bytes)")
