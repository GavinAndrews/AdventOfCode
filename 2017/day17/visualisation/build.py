"""Build spinlock.html: the spinlock's circular buffer filling up, the values around 2017, and every value that ever lands
right after 0.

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
SCRIPT = os.path.join(DAY_DIR, "day17.py")


def solve(input_path):
    """Run day17.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "spinlock.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day17.py's read_step(), spin(), part1() and part2(); part2()'s trace hook reports each value
# inserted right after 0.
fns = runpy.run_path(SCRIPT)


def dataset(name):
    step = fns["read_step"](os.path.join(DAY_DIR, name))
    frames = []
    for k in range(26):
        buf, pos = fns["spin"](step, k)
        frames.append({"buf": buf, "pos": pos})
    buf, pos = fns["spin"](step)
    after = []
    p2 = fns["part2"](step, trace=after.append)
    return {"step": step, "frames": frames, "near": buf[max(0, pos - 12):pos + 13], "nearAt": min(pos, 12), "pos": pos,
            "after": after, "answers": [fns["part1"](step), p2]}


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"][0] == 638 and data["input"]["answers"] == [1547, 31154878]
print(len(data["input"]["after"]), data["input"]["after"][-3:])
write(data)
