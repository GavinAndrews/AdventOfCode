"""Build two-factor-authentication.html: the little screen after every instruction, as the rectangles and rotations draw the letters.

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
SCRIPT = os.path.join(DAY_DIR, "day08.py")


def solve(input_path):
    """Run day08.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "two-factor-authentication.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day8.kt), and there is no Kotlin compiler here, so this build repeats it in
# Python: a screen of pixels (50 x 6 for the puzzle, 7 x 3 for the example), where "rect AxB" lights
# the top-left A x B, and "rotate row" / "rotate column" shift a row right or a column down, wrapping.
# Part 1 counts the lit pixels; part 2 reads the letters the screen shows. Day8Test.kt also runs
# bonus.txt, a second screen program kept with the day.
import re


def run(lines, W, H):
    px = [[0] * W for _ in range(H)]
    frames = [{"op": "", "rows": ["".join(".#"[v] for v in r) for r in px], "touch": []}]
    for l in lines:
        a, b = map(int, re.findall(r"\d+", l))
        if l.startswith("rect"):
            for y in range(b):
                for x in range(a):
                    px[y][x] = 1
            touch = ["rect", a, b]
        elif "row" in l:
            px[a] = px[a][-b % W:] + px[a][:-b % W] if b % W else px[a]
            touch = ["row", a, b]
        else:
            col = [px[y][a] for y in range(H)]
            col = col[-b % H:] + col[:-b % H] if b % H else col
            for y in range(H):
                px[y][a] = col[y]
            touch = ["col", a, b]
        frames.append({"op": l, "rows": ["".join(".#"[v] for v in r) for r in px], "touch": touch})
    return frames


def dataset(name, W, H, label, letters=None):
    lines = [l.strip() for l in open(os.path.join(DAY_DIR, name)) if l.strip()]
    frames = run(lines, W, H)
    lit = sum(r.count("#") for r in frames[-1]["rows"])
    return {"label": label, "W": W, "H": H, "frames": frames, "answers": [lit, letters]}


data = {"example": dataset("test.txt", 7, 3, "Example"),
        "input": dataset("input.txt", 50, 6, "Your input", "AFBUPZBJPS"),
        "bonus": dataset("bonus.txt", 50, 6, "bonus.txt")}
assert data["example"]["frames"][-1]["rows"] == [".#..#.#", "#.#....", ".#....."]
assert data["input"]["answers"][0] == 123
write(data)
