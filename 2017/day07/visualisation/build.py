"""Build recursive-circus.html: the tower as a tree from the bottom program, every subtree's total weight, and the one program that
unbalances it.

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
SCRIPT = os.path.join(DAY_DIR, "day07.py")


def solve(input_path):
    """Run day07.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "recursive-circus.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day07.py's read_tower(), part1(), totals() and part2(); sends the tree as parent indices.
fns = runpy.run_path(SCRIPT)


def dataset(name):
    tower, weight = fns["read_tower"](os.path.join(DAY_DIR, name))
    bottom = fns["part1"](tower)
    total = fns["totals"](tower, weight)
    fixed, odd, parent = fns["part2"](tower, weight)
    order = [bottom]
    for n in order:
        order.extend(sorted(tower.successors(n)))
    idx = {n: i for i, n in enumerate(order)}
    par = [-1] + [idx[next(iter(tower.predecessors(n)))] for n in order[1:]]
    return {"names": order, "parent": par, "weight": [weight[n] for n in order], "total": [total[n] for n in order],
            "odd": idx[odd], "answers": [bottom, fixed]}


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"] == ["tknk", 60] and data["input"]["answers"] == ["cyrupz", 193]
write(data)
