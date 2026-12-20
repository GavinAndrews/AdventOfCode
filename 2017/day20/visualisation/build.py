"""Build particle-swarm.html: the particle swarm flying apart, the collisions that destroy particles, and the particle that stays
nearest the origin.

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
    out = os.path.join(HERE, "particle-swarm.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day20.py's read_particles(), part1() and part2(); part2()'s trace hook gives the tick on which
# each particle is destroyed.
fns = runpy.run_path(SCRIPT)


def dataset(name, p1=True):
    ps = fns["read_particles"](os.path.join(DAY_DIR, name))
    died = [-1] * len(ps)
    tick = [0]

    def trace(alive, crashed):
        tick[0] += 1
        for i in crashed:
            died[i] = tick[0]

    left = fns["part2"](ps, trace)
    return {"particles": ps, "died": died, "answers": [fns["part1"](ps) if p1 else None, left]}


data = {"example": dataset("test.txt"), "example2": dataset("test2.txt", p1=False), "input": dataset("input.txt")}
assert data["example"]["answers"][0] == 0 and data["example2"]["answers"][1] == 1 and data["input"]["answers"] == [144, 477]
print(max(data["input"]["died"]))
write(data)
