"""Build medicine-for-rudolph.html: the medicine molecule as tokens, its Rn ... Y ... Ar brackets, and the count that gives the fewest
steps.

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
SCRIPT = os.path.join(DAY_DIR, "day19.py")


def solve(input_path):
    """Run day19.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "medicine-for-rudolph.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import re

sol = runpy.run_path(SCRIPT)
read_machine, part1, part2, fewest_steps, one_step = sol["read_machine"], sol["part1"], sol["part2"], sol["fewest_steps"], sol["one_step"]


def tokens_with_depth(molecule):
    out, depth = [], 0
    for t in re.findall(r"[A-Z][a-z]?", molecule):
        if t == "Ar":
            depth -= 1
        out.append([t, depth])
        if t == "Rn":
            depth += 1
    assert depth == 0
    return out


rules, molecule = read_machine(os.path.join(DAY_DIR, "input.txt"))
per_rule = [[a, b, sum(1 for _ in re.finditer(a, molecule))] for a, b in rules]
data = {"input": {"rules": [list(r) for r in rules], "molecule": molecule, "tokens": tokens_with_depth(molecule),
                  "per_rule": per_rule, "answers": [part1(rules, molecule), part2(rules, molecule)]}}
er, _ = read_machine(os.path.join(DAY_DIR, "test2.txt"))
ex = []
for m in ("HOH", "HOHOHO"):
    ex.append({"molecule": m, "made": sorted(one_step(er[2:], m)), "steps": fewest_steps(er, m)})
data["example"] = {"rules": [list(r) for r in er], "cases": ex}
assert data["input"]["answers"] == [535, 212] and [len(c["made"]) for c in ex] == [4, 7] and [c["steps"] for c in ex] == [3, 6]
write(data)
