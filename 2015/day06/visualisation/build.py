"""Build probably-a-fire-hazard.html: the million lights replayed instruction by instruction, on and off for part 1 and by brightness for
part 2.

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
SCRIPT = os.path.join(DAY_DIR, "day06.py")


def solve(input_path):
    """Run day06.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "probably-a-fire-hazard.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import numpy as np

sol = runpy.run_path(SCRIPT)
parse, part1, part2 = sol["parse"], sol["part1"], sol["part2"]


def dataset(steps, label):
    on = np.zeros((1000, 1000), dtype=bool)
    br = np.zeros((1000, 1000), dtype=np.int32)
    lit, bright = [], []
    for action, x1, y1, x2, y2 in steps:
        s = (slice(y1, y2 + 1), slice(x1, x2 + 1))
        if action == "turn on":
            on[s] = True
            br[s] += 1
        elif action == "turn off":
            on[s] = False
            br[s] = np.maximum(br[s] - 1, 0)
        else:
            on[s] = ~on[s]
            br[s] += 2
        lit.append(int(on.sum()))
        bright.append(int(br.sum()))
    acts = {"turn on": 0, "turn off": 1, "toggle": 2}
    return {"label": label, "steps": [[acts[a], *r] for a, *r in steps], "lit": lit, "bright": bright,
            "answers": [part1(steps), part2(steps)], "maxb": int(br.max())}


ex = parse(["turn on 0,0 through 999,999", "toggle 0,0 through 999,0", "turn off 499,499 through 500,500"])
data = {"example": dataset(ex, "Example"), "input": dataset(parse(open(os.path.join(DAY_DIR, "input.txt"))), "Your instructions")}
for d in data.values():
    assert d["lit"][-1] == d["answers"][0] and d["bright"][-1] == d["answers"][1]
assert data["input"]["answers"] == [377891, 14110788]
write(data)
