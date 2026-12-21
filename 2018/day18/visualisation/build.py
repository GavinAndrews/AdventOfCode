"""Build settlers-of-the-north-pole.html: the lumber collection area minute by minute, its open ground, trees and lumberyards, and the cycle
it settles into.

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
SCRIPT = os.path.join(DAY_DIR, "day18.py")


def solve(input_path):
    """Run day18.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "settlers-of-the-north-pole.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day18.py's make_grid() and step() minute by minute until a whole grid repeats, and
# checks part1() and part2() against the frames (part 2 = the frame that minute 1000000000
# lands on in the cycle).
import re

fns = runpy.run_path(SCRIPT)


def dataset(name):
    lines = [l.strip() for l in open(os.path.join(DAY_DIR, name)) if l.strip()]
    w, h, grid = fns["make_grid"](lines)
    frames, seen = [], {}
    while True:
        s = "".join(grid[(x, y)] for y in range(h) for x in range(w))
        if s in seen:
            start = seen[s]
            break
        seen[s] = len(frames)
        frames.append(s)
        grid = fns["step"](w, h, grid)
    period = len(frames) - start
    value = lambda f: f.count("|") * f.count("#")
    p1 = value(frames[10]) if len(frames) > 10 else value(frames[start + (10 - start) % period])
    target = 1000000000
    p2 = value(frames[target if target < len(frames) else start + (target - start) % period])
    assert p1 == fns["part1"](lines), (p1, fns["part1"](lines))
    if name == "input.txt":
        assert p2 == fns["part2"](lines)
    # frames are run-length encoded: a character, then its count when that is more than 1
    def rle(f):
        return "".join(m.group(1) + (str(len(m.group(0))) if len(m.group(0)) > 1 else "") for m in re.finditer(r"([.|#])\1*", f))
    return {"w": w, "h": h, "frames": [rle(f) for f in frames], "start": start, "period": period, "answers": [p1, p2]}


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"][0] == 1147 and data["input"]["answers"] == [466312, 176782]
print({k: (v["answers"], len(v["frames"]), v["start"], v["period"]) for k, v in data.items()})
write(data)
