"""Build stream-processing.html: the stream character by character: groups by depth, garbage, and what each ! cancels.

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
SCRIPT = os.path.join(DAY_DIR, "day09.py")


def solve(input_path):
    """Run day09.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "stream-processing.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day09.py's read_stream() and process(); process()'s trace hook gives each character's role
# (open, close, comma, garbage-start, garbage, bang, cancelled, garbage-end) and the group depth after it.
fns = runpy.run_path(SCRIPT)
CODE = {"open": "o", "close": "c", "comma": ",", "garbage-start": "<", "garbage": "g", "bang": "!", "cancelled": "x", "garbage-end": ">"}


def dataset(name, label):
    s = fns["read_stream"](os.path.join(DAY_DIR, name))
    kinds, depth = [], []
    ans = fns["process"](s, lambda i, kind, d: (kinds.append(CODE[kind]), depth.append(d)))
    return {"label": label, "text": s, "kinds": "".join(kinds), "depth": depth, "answers": list(ans)}


data = {}
for k in range(15):
    name = "test.txt" if k == 0 else f"test{k + 1}.txt"
    want = fns["SCORES"][k] if k < 8 else fns["GARBAGE"][k - 8]
    d = dataset(name, f"Example {k + 1}: {'score' if k < 8 else 'garbage'} {want}")
    assert d["answers"][0 if k < 8 else 1] == want
    data["example" if k == 0 else f"example{k + 1}"] = d
data["input"] = dataset("input.txt", "Your input")
assert data["input"]["answers"] == [10050, 4482]
write(data)
