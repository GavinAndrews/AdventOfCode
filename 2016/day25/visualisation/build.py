"""Build clock-signal.html: the output of every starting value of a until the clock signal breaks, up to the first one that
never does.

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
    out = os.path.join(HERE, "clock-signal.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day25.py's read_program() and signal(); signal()'s trace hook gives each output value.
fns = runpy.run_path(SCRIPT)
prog = fns["read_program"](os.path.join(DAY_DIR, "input.txt"))
answer = fns["part1"](prog)
rows = []
for a in range(1, answer + 21):
    outs = []
    ok = fns["signal"](prog, a, lambda o: outs.append(o) if len(outs) < 24 else None)
    rows.append({"a": a, "outs": outs, "ok": ok})
# the program sets d = a + c * b from its first lines (cpy 7 c, cpy 365 b)
consts = [int(l[1]) for l in prog[1:3]]
data = {"input": {"rows": rows, "base": consts[0] * consts[1], "answers": [answer]}}
assert answer == 175 and data["input"]["base"] == 2555
write(data)
