"""Build the-stars-align.html: the moving points converging on their message, the bounding box shrinking until the moment it is
smallest.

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
SCRIPT = os.path.join(DAY_DIR, "day10.py")


def solve(input_path):
    """Run day10.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "the-stars-align.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day10.py's read_points(), settle(), picture() and read_letters(); the page moves the
# points itself (position + t * velocity).
fns = runpy.run_path(SCRIPT)


def dataset(name):
    pts = fns["read_points"](os.path.join(DAY_DIR, name))
    t = fns["settle"](pts)
    rows = fns["picture"](pts, t)
    letters = fns["read_letters"](rows) if len(rows) == 10 else "HI"
    return {"points": [list(p) for p in pts], "t": t, "rows": rows, "answers": [letters, t]}


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"] == ["HI", 3] and data["input"]["answers"] == ["AJZNXHKE", 10905]
print({k: v["answers"] for k, v in data.items()})
write(data)
