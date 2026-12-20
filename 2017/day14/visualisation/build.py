"""Build disk-defragmentation.html: the 128 x 128 disk built from knot hashes, with every region of used squares found and sized.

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
SCRIPT = os.path.join(DAY_DIR, "day14.py")


def solve(input_path):
    """Run day14.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "disk-defragmentation.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day14.py's read_key(), disk_rows(), part1() and regions().
fns = runpy.run_path(SCRIPT)


def dataset(name):
    key = fns["read_key"](os.path.join(DAY_DIR, name))
    rows = fns["disk_rows"](key)
    regs = sorted(fns["regions"](rows), key=lambda r: min(r))  # in reading order of their first square
    rid = [[-1] * 128 for _ in range(128)]
    for i, reg in enumerate(regs):
        for r, c in reg:
            rid[r][c] = i
    return {"key": key, "rows": [f"{x:032x}" for x in rows], "region": [[x for x in row] for row in rid],
            "sizes": [len(r) for r in regs], "answers": [fns["part1"](rows), len(regs)]}


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"] == [8108, 1242] and data["input"]["answers"] == [8140, 1182]
write(data)
