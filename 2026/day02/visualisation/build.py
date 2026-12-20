"""Build waypoints.html: run ../day02.py on the puzzle's first example program and on the real input and inject each program
with day02.py's rearranged order (part 2) and both distances. The page re-walks both programs and
checks the distances.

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
SCRIPT = os.path.join(DAY_DIR, "day02.py")


def solve(input_path):
    """Run day02.py on input_path (it reads input.txt from the current directory).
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
    printed = dict(line.split(": ", 1) for line in lines if line.startswith("Part"))
    printed["lines"] = lines
    return ns, printed


def write(data):
    with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
        html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
    out = os.path.join(HERE, "waypoints.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def dataset(name, path):
    ns, printed = solve(path)
    program = ns["lines"][0].strip()
    lines = printed["lines"]
    p1, order, p2 = int(lines[0]), lines[-2], int(lines[-1])
    assert ns["order"] == list(order) and sorted(order) == sorted(program)
    print(name, len(program), "colours:", p1, p2)
    return {"name": name, "program": program, "order": order, "answers": [p1, p2]}


with tempfile.TemporaryDirectory() as tmp:
    example = os.path.join(tmp, "example.txt")
    with open(example, "w") as f:
        f.write("obbvb\n")
    data = {"example": dataset("example", example)}
data["input"] = dataset("input", os.path.join(DAY_DIR, "input.txt"))
write(data)
