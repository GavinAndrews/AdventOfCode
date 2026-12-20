"""Build claw-machines.html: run ../day13.py on the example and on the real input and inject the machines with day13.py's tokens
for each, in both parts. The page solves each machine again with Cramer's rule (BigInt) and checks
the totals.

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
SCRIPT = os.path.join(DAY_DIR, "day13.py")


def solve(input_path):
    """Run day13.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "claw-machines.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def dataset(name, path):
    ns, printed = solve(path)
    S, tokens = ns["SHIFT"], ns["tokens"]
    ms = ns["machines"]
    t1 = [tokens(*m) for m in ms]
    t2 = [tokens(*m[:4], m[4] + S, m[5] + S) for m in ms]
    assert [str(sum(t1)), str(sum(t2))] == [printed["Part 1"], printed["Part 2"]]
    print(name, len(ms), "machines", sum(1 for t in t1 if t), "winnable in part 1,", sum(1 for t in t2 if t), "in part 2")
    return {"name": name, "machines": [list(m) for m in ms], "shift": str(S), "tokens": [t1, [str(t) for t in t2]],
            "answers": [printed["Part 1"], printed["Part 2"]]}


write({"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))})
