"""Build alchemical-reduction.html: the polymer reacting on a stack, unit by unit, and how short it gets with each letter taken out.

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
SCRIPT = os.path.join(DAY_DIR, "day05.py")


def solve(input_path):
    """Run day05.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "alchemical-reduction.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day05.py's react() and part1()/part2(). For the example it records the stack after every
# unit; for the input, the stack's depth through the scan and the length with each letter removed.
import string

fns = runpy.run_path(SCRIPT)
react = fns["react"]


def dataset(name):
    polymer = open(os.path.join(DAY_DIR, name)).read().strip()
    reacted = "".join(react(polymer))
    without = {c: len(react(u for u in reacted if u.lower() != c)) for c in string.ascii_lowercase if c in polymer.lower()}
    assert len(reacted) == fns["part1"](polymer) and min(without.values()) == fns["part2"](polymer)
    out = {"length": len(polymer), "without": without, "answers": [len(reacted), min(without.values())]}
    stack, depth, frames = [], [], []
    for u in polymer:  # the same test as react(), step by step
        popped = bool(stack and stack[-1] != u and stack[-1].lower() == u.lower())
        if popped:
            stack.pop()
        else:
            stack.append(u)
        depth.append(len(stack))
        if len(polymer) <= 60:
            frames.append(["".join(stack), u, popped])
    if frames:
        out["polymer"], out["frames"] = polymer, frames
    else:
        step = 100 if len(depth) >= 20000 else max(1, len(depth) // 1500)
        out["depth"] = depth[::step]
        out["every"] = step
    return out


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"] == [10, 4] and data["input"]["answers"] == [10978, 4840]
print({k: v["answers"] for k, v in data.items()})
write(data)
