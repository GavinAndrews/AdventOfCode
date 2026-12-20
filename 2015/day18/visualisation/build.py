"""Build like-a-gif-for-your-yard.html: all hundred steps of the light grid's Game of Life, with and without the corners stuck on, and the
count of lights lit.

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
SCRIPT = os.path.join(DAY_DIR, "day18.py")


def solve(input_path):
    """Run day18.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "like-a-gif-for-your-yard.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


sol = runpy.run_path(SCRIPT)
run, read_grid, corners_on = sol["run"], sol["read_grid"], sol["corners_on"]


def enc(g):
    # each row as a string of hex digits, 4 lights per digit
    w = g.shape[1]
    out = []
    for row in g:
        bits = "".join(map(str, row.tolist())) + "0" * (-w % 4)
        out.append("".join("%x" % int(bits[i:i + 4], 2) for i in range(0, len(bits), 4)))
    return out


def dataset(grid, steps, stuck, label):
    frames = [enc(corners_on(grid) if stuck else grid)]
    lit = [int((corners_on(grid) if stuck else grid).sum())]
    answer = run(grid, steps, stuck, lambda g: (frames.append(enc(g)), lit.append(int(g.sum()))))
    return {"label": label, "W": grid.shape[1], "H": grid.shape[0], "stuck": stuck, "frames": frames, "lit": lit, "answer": answer}


ex, inp = read_grid(os.path.join(DAY_DIR, "test.txt")), read_grid(os.path.join(DAY_DIR, "input.txt"))
data = {"example": dataset(ex, 4, False, "Example"), "example2": dataset(ex, 5, True, "Example, corners stuck"),
        "input": dataset(inp, 100, False, "Part 1"), "input2": dataset(inp, 100, True, "Part 2: corners stuck")}
assert [data[k]["answer"] for k in data] == [4, 17, 768, 781]
write(data)
