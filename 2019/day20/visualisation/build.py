"""Build donut-maze.html: the shortest path through the donut maze, through its portals, and in part 2 down and up the
recursive levels.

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
SCRIPT = os.path.join(DAY_DIR, "day20.py")


def solve(input_path):
    """Run day20.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "donut-maze.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# day20.py keeps the maze in module globals and prints the shortest paths it finds with
# networkx, so each maze gets a fresh run of the module, and the paths are read from what
# part1() and part2() print (each reads the maze itself, so each gets its own run):  "(step : x,y)"  and  "step: x,y,level".
#
# Part 1: every open tile is a node, joined to its open neighbours, and each pair of portal
#   tiles with the same two-letter name is joined too. The answer is the shortest path's steps.
# Part 2: the maze is copied into 30 levels. An inner portal leads one level down and an outer
#   one level up; on level 0 the outer portals are walls, and AA and ZZ exist only there.
import re


def dataset(name):
    out = {"grid": [l.rstrip("\n") for l in open(os.path.join(DAY_DIR, name))]}
    for part in (1, 2):
        ns = runpy.run_path(SCRIPT)
        buf = io.StringIO()
        old = os.getcwd()
        os.chdir(DAY_DIR)
        try:
            with contextlib.redirect_stdout(buf):
                # each part reads the maze into the globals itself, so never both in one run
                ns["part1" if part == 1 else "part2"](name)
        except Exception:  # networkx: no path (the puzzle's second example has none in part 2)
            if part == 2:
                out["path2"] = None
                continue
            raise
        finally:
            os.chdir(old)
        text = buf.getvalue()
        if part == 1:
            out["path1"] = [[int(a), int(b)] for a, b in re.findall(r"\(\d+ : (\d+),(\d+)\)", text)]
        else:
            out["path2"] = [[int(a), int(b), int(c)] for a, b, c in re.findall(r"^\d+: (\d+),(\d+),(\d+)", text, re.M)]
    out["answers"] = [len(out["path1"]) - 1, len(out["path2"]) - 1 if out["path2"] else None]
    return out


ex = dataset("test.txt")
assert ex["answers"] == [23, 26], ex["answers"]
ex2 = dataset("test2.txt")
assert ex2["answers"] == [58, None], ex2["answers"]
ex3 = dataset("test3.txt")
assert ex3["answers"][1] == 396, ex3["answers"]
inp = dataset("input.txt")
assert inp["answers"] == [490, 5648], inp["answers"]
print("examples", ex["answers"], ex2["answers"], ex3["answers"], "input", inp["answers"])
write({"example": ex, "example2": ex2, "example3": ex3, "input": inp})
