"""Build four-dimensional-adventure.html: the fixed points in spacetime, in two flat views of the four dimensions, joined into constellations
one at a time.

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
SCRIPT = os.path.join(DAY_DIR, "day25.py")


def solve(input_path):
    """Run day25.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "four-dimensional-adventure.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day25.py's read_points() and constellations() for the four examples and the input, and
# hands the page the points, the groups in the order the search found them, and every link.
fns = runpy.run_path(SCRIPT)


def dataset(name):
    pts = fns["read_points"](os.path.join(DAY_DIR, name))
    groups = fns["constellations"](pts)
    links = [[i, j] for i in range(len(pts)) for j in range(i + 1, len(pts)) if fns["linked"](pts[i], pts[j])]
    return {"points": [list(p) for p in pts], "groups": groups, "links": links, "answer": len(groups)}


data = {k: dataset(f) for k, f in [("example", "test.txt"), ("example2", "test2.txt"), ("example3", "test3.txt"),
                                   ("example4", "test4.txt"), ("input", "input.txt")]}
assert [data[k]["answer"] for k in ("example", "example2", "example3", "example4")] == [2, 4, 3, 8]
assert data["input"]["answer"] == 370
print({k: (v["answer"], len(v["points"]), len(v["links"])) for k, v in data.items()})
write(data)
