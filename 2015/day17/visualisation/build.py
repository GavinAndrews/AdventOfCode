"""Build no-such-thing-as-too-much.html: every combination of containers that holds the eggnog exactly, grouped by how many containers it
uses.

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
    out = os.path.join(HERE, "no-such-thing-as-too-much.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import itertools

sol = runpy.run_path(SCRIPT)
read_containers, solve, fits_by_size = sol["read_containers"], sol["solve"], sol["fits_by_size"]


def dataset(containers, litres, label):
    combos = []
    for k in range(1, len(containers) + 1):
        for idx in itertools.combinations(range(len(containers)), k):
            if sum(containers[i] for i in idx) == litres:
                combos.append(sum(1 << i for i in idx))
    fits = fits_by_size(containers, litres)
    return {"label": label, "containers": containers, "litres": litres, "combos": combos,
            "fits": [fits[k] for k in range(1, len(containers) + 1)], "answers": list(solve(containers, litres))}


data = {"example": dataset(read_containers(os.path.join(DAY_DIR, "test.txt")), 25, "Example: 25 litres"),
        "input": dataset(read_containers(os.path.join(DAY_DIR, "input.txt")), 150, "Your containers: 150 litres")}
assert data["example"]["answers"] == [4, 3] and data["input"]["answers"] == [1638, 17]
assert all(len(v["combos"]) == v["answers"][0] for v in data.values())
write(data)
