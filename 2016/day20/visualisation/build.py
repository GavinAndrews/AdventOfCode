"""Build firewall-rules.html: the blocked IP ranges along the whole address space, merged, and the few gaps left allowed.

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
SCRIPT = os.path.join(DAY_DIR, "day20.py")


def solve(input_path):
    """Run day20.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "firewall-rules.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day20.py's read_blocked(), merge(), gaps() and solve().
fns = runpy.run_path(SCRIPT)


def dataset(name, highest, label):
    b = fns["read_blocked"](os.path.join(DAY_DIR, name))
    return {"label": label, "highest": highest, "blocked": [list(x) for x in b], "merged": fns["merge"](b),
            "gaps": [list(g) for g in fns["gaps"](b, highest)], "answers": list(fns["solve"](b, highest))}


data = {"example": dataset("test.txt", 9, "Example"), "input": dataset("input.txt", fns["HIGHEST"], "Your input")}
assert data["example"]["answers"] == [3, 2] and data["input"]["answers"] == [22887907, 109]
print(len(data["input"]["blocked"]), len(data["input"]["merged"]), len(data["input"]["gaps"]))
write(data)
