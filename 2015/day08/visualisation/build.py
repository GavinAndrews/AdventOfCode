"""Build matchsticks.html: every string literal with its escapes picked out, and the characters of code, in memory and re-
encoded.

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
SCRIPT = os.path.join(DAY_DIR, "day08.py")


def solve(input_path):
    """Run day08.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "matchsticks.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import ast
import re

sol = runpy.run_path(SCRIPT)
read_strings, part1, part2 = sol["read_strings"], sol["part1"], sol["part2"]


def tokens(s):
    """Split a literal into [text, kind]: 0 plain, 1 outer quote, 2 \\\\, 3 \\", 4 \\xHH."""
    out = [['"', 1]]
    for m in re.finditer(r'\\\\|\\"|\\x[0-9a-f]{2}|.', s[1:-1]):
        t = m[0]
        out.append([t, 2 if t == "\\\\" else 3 if t == '\\"' else 4 if t.startswith("\\x") else 0])
    out.append(['"', 1])
    assert "".join(t for t, _ in out) == s
    return out


def dataset(path, label):
    ss = read_strings(path)
    rows = [{"t": tokens(s), "code": len(s), "mem": len(ast.literal_eval(s)), "enc": len(s) + 2 + s.count('"') + s.count("\\")} for s in ss]
    return {"label": label, "rows": rows, "answers": [part1(ss), part2(ss)]}


data = {"example": dataset(os.path.join(DAY_DIR, "test.txt"), "Example"), "input": dataset(os.path.join(DAY_DIR, "input.txt"), "Your list")}
assert data["example"]["answers"] == [12, 19] and data["input"]["answers"] == [1350, 2085]
for d in data.values():
    assert sum(r["code"] - r["mem"] for r in d["rows"]) == d["answers"][0]
    assert sum(r["enc"] - r["code"] for r in d["rows"]) == d["answers"][1]
    assert all(r["mem"] == sum(1 for t, k in r["t"] if k != 1) for r in d["rows"])
write(data)
