"""Build aunt-sue.html: all 500 Aunt Sues, crossed off one reading at a time until one is left, by both readings of the
ticker tape.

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
SCRIPT = os.path.join(DAY_DIR, "day16.py")


def solve(input_path):
    """Run day16.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "aunt-sue.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


sol = runpy.run_path(SCRIPT)
read_sues, find, TICKER, COMPARE = sol["read_sues"], sol["find"], sol["TICKER"], sol["COMPARE"]

sues = read_sues(os.path.join(DAY_DIR, "input.txt"))
order = list(TICKER)
rows = [[sues[n].get(k, -1) for k in order] for n in sorted(sues)]
data = {"input": {"things": order, "ticker": [TICKER[k] for k in order], "ops": [{int.__gt__: ">", int.__lt__: "<"}.get(COMPARE.get(k), "=") for k in order],
                  "sues": rows, "answers": [find(sues), find(sues, True)]}}
assert data["input"]["answers"] == [213, 323]
write(data)
