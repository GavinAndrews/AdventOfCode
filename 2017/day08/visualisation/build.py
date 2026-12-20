"""Build i-heard-you-like-registers.html: every register's value through the program, which instructions ran, and the largest values at the
end and ever.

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
    out = os.path.join(HERE, "i-heard-you-like-registers.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day08.py's read_program() and run(); run()'s trace hook reports after each instruction which
# register it targets, that register's value, and whether the condition let it run.
fns = runpy.run_path(SCRIPT)


def dataset(name):
    prog = fns["read_program"](os.path.join(DAY_DIR, name))
    regs = sorted({p[0] for p in prog} | {p[4] for p in prog})
    idx = {r: i for i, r in enumerate(regs)}
    steps = []
    ans = fns["run"](prog, lambda t, v, ok: steps.append([idx[t], v, int(ok)]))
    return {"regs": regs, "lines": [" ".join(p) for p in prog] if len(prog) < 20 else None, "steps": steps, "answers": list(ans)}


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"] == [1, 10] and data["input"]["answers"] == [6611, 6619]
write(data)
