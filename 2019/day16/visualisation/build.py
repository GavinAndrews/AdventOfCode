"""Build flawed-frequency.html: the FFT phase by phase, its pattern matrix, and part 2's running sums from the message offset.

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
    out = os.path.join(HERE, "flawed-frequency.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The page runs the FFT itself; this hands it each signal and day16.py's answers to check.
fns = runpy.run_path(SCRIPT)


def dataset(name, parts):
    s = fns["read"](os.path.join(DAY_DIR, name))
    return {"signal": s, "answers": [fns["part1"](s) if 1 in parts else None, fns["part2"](s) if 2 in parts else None]}


data = {
    "example": dataset("test.txt", [1]), "example2": dataset("test2.txt", [1]), "example3": dataset("test3.txt", [1]),
    "example4": dataset("test4.txt", [2]), "example5": dataset("test5.txt", [2]), "example6": dataset("test6.txt", [2]),
    "input": dataset("input.txt", [1, 2]),
}
assert data["example"]["answers"][0] == "24176176" and data["example6"]["answers"][1] == "53553731"
assert data["input"]["answers"] == ["40580215", "22621597"], data["input"]["answers"]
print({k: v["answers"] for k, v in data.items()})
write(data)
