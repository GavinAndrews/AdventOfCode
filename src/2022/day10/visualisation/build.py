"""Build crt.html: run ../day10.py on the larger example (test2.txt) and on the real input, read the X register at
every cycle from its callback output and the screen from its crt list, read the eight capital
letters off the screen with the usual 4x6 letter shapes, and check both against the recorded
answers. The page replays the CPU cycle by cycle and draws the sprite and the screen.

Run from anywhere:  python build.py
"""
import contextlib
import io
import json
import os
import runpy
import shutil
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
SCRIPT = os.path.join(DAY_DIR, "day10.py")


def solve(input_path):
    """Run day10.py on input_path (it reads input.txt from the current directory).
    Returns its global names and its printed answers."""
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
    lines = out.getvalue().splitlines()
    printed = dict(line.split(": ", 1) for line in lines if line.startswith("Part") and ": " in line)
    printed["lines"] = lines
    return ns, printed


def write(data):
    with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
        html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
    out = os.path.join(HERE, "crt.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import re

# The 4-wide, 6-high capital letters the puzzles draw, as rows of '#' and '.'.
FONT = {
    "A": ".##.|#..#|#..#|####|#..#|#..#", "B": "###.|#..#|###.|#..#|#..#|###.", "C": ".##.|#..#|#...|#...|#..#|.##.",
    "E": "####|#...|###.|#...|#...|####", "F": "####|#...|###.|#...|#...|#...", "G": ".##.|#..#|#...|#.##|#..#|.###",
    "H": "#..#|#..#|####|#..#|#..#|#..#", "I": ".###|..#.|..#.|..#.|..#.|.###", "J": "..##|...#|...#|...#|#..#|.##.",
    "K": "#..#|#.#.|##..|#.#.|#.#.|#..#", "L": "#...|#...|#...|#...|#...|####", "O": ".##.|#..#|#..#|#..#|#..#|.##.",
    "P": "###.|#..#|#..#|###.|#...|#...", "R": "###.|#..#|#..#|###.|#.#.|#..#", "S": ".###|#...|#...|.##.|...#|###.",
    "U": "#..#|#..#|#..#|#..#|#..#|.##.", "Y": "#...|#...|.#.#|..#.|..#.|..#.", "Z": "####|...#|..#.|.#..|#...|####",
}
GLYPH = {v: k for k, v in FONT.items()}


def dataset(name, path):
    ns, printed = solve(path)
    xs = [int(m.group(2)) for m in (re.match(r"Cycle=(\d+) IP=\d+ X=(-?\d+)", l) for l in printed["lines"]) if m]
    crt = ns["crt"][:240]
    rows = ["".join("#" if crt[r * 40 + c] else "." for c in range(40)) for r in range(6)]
    letters = "".join(GLYPH.get("|".join(row[i * 5:i * 5 + 4] for row in rows), "?") for i in range(8))
    got = [ns["signal_strength"], letters]
    if name == "example":
        assert got[0] == 13140, got
        letters = None  # the example draws stripes, not letters
    print(name, got)
    return {"name": name, "program": [l.strip() for l in open(path) if l.strip()], "x": xs[:240], "rows": rows,
            "answers": [got[0], letters]}


ex = dataset("example", os.path.join(DAY_DIR, "test2.txt"))
inp = dataset("input", os.path.join(DAY_DIR, "input.txt"))
recorded = re.findall(r"Your puzzle answer was (\w+)", open(os.path.join(DAY_DIR, "day10.txt"), encoding="utf-8").read())
assert [str(inp["answers"][0]), inp["answers"][1]] == recorded, (inp["answers"], recorded)
write({"example": ex, "input": inp})
