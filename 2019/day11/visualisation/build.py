"""Build space-police.html: the hull-painting robot's walk, panel by panel, from a black start (part 1) and a white one (part
2's registration identifier).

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
SCRIPT = os.path.join(DAY_DIR, "day11.py")


def solve(input_path):
    """Run day11.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "space-police.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# day11.py's part() runs the robot; its trail argument records every panel it paints, in order,
# which is all the page needs to replay the walk.
fns = runpy.run_path(SCRIPT)
inp = os.path.join(DAY_DIR, "input.txt")
out = {}
for key, start in (("p1", 0), ("p2", 1)):
    trail = []
    grid = fns["part"](inp, start, trail)
    out[key] = {"trail": [list(t) for t in trail], "panels": len(grid), "start": start,
                "text": fns["render"](grid) if start else None}
assert out["p1"]["panels"] == 2392, out["p1"]["panels"]
print("panels", out["p1"]["panels"], "moves", len(out["p1"]["trail"]), len(out["p2"]["trail"]))
print(out["p2"]["text"])
write({"input": out})
