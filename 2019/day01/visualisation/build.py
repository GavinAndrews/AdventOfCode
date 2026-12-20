"""Build tyranny-of-the-rocket-equation.html: each module's fuel, and the fuel for the fuel, step by step down to nothing.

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
SCRIPT = os.path.join(DAY_DIR, "day01.py")


def solve(input_path):
    """Run day01.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "tyranny-of-the-rocket-equation.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day01.py's calculateFuelPart1/2 for every module, and records part 2's chain for each
# (mass, then its fuel, then the fuel's fuel, ... until the formula gives nothing more).
fns = runpy.run_path(SCRIPT)
f1, f2 = fns["calculateFuelPart1"], fns["calculateFuelPart2"]


def chain(mass):
    out = []
    while (mass := f1(mass)) > 0:
        out.append(mass)
    return out


def dataset(name):
    masses = [int(l) for l in open(os.path.join(DAY_DIR, name)) if l.strip()]
    chains = [chain(m) for m in masses]
    assert all(sum(c) == f2(m) for m, c in zip(masses, chains))
    return {"masses": masses, "chains": chains,
            "answers": [fns["part1"](os.path.join(DAY_DIR, name)), fns["part2"](os.path.join(DAY_DIR, name))]}


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"] == [2 + 2 + 654 + 33583, 2 + 2 + 966 + 50346]
assert data["input"]["answers"] == [3403509, 5102369], data["input"]["answers"]
print({k: v["answers"] for k, v in data.items()}, len(data["input"]["masses"]))
write(data)
