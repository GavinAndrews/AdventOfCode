"""Build opening-the-turing-lock.html: the program and how often each line runs, and register a's Collatz path down to 1 as b counts the
steps.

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
SCRIPT = os.path.join(DAY_DIR, "day23.py")


def solve(input_path):
    """Run day23.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "opening-the-turing-lock.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


sol = runpy.run_path(SCRIPT)
run, read_program = sol["run"], sol["read_program"]


def dataset(program, a, label):
    counts, path = [0] * len(program), []
    loop = max(i for i, p in enumerate(program) if p[0] == "jio")  # the Collatz loop's test, "jio a, +8"

    def trace(pc, reg):
        counts[pc] += 1
        if pc == loop:
            path.append(reg["a"])

    reg = run(program, a, trace)
    return {"label": label, "a0": a, "program": [" ".join(p) for p in program], "counts": counts, "loop": loop,
            "path": path, "regs": reg}


ex, inp = read_program(os.path.join(DAY_DIR, "test.txt")), read_program(os.path.join(DAY_DIR, "input.txt"))
data = {"example": dataset(ex, 0, "Example"), "input": dataset(inp, 0, "Part 1: a = 0"), "input2": dataset(inp, 1, "Part 2: a = 1")}
assert data["example"]["regs"]["a"] == 2
for k, want in (("input", 170), ("input2", 247)):
    d = data[k]
    assert d["regs"]["b"] == want and len(d["path"]) == want + 1 and d["path"][-1] == 1
    assert all(n // 2 == m if n % 2 == 0 else 3 * n + 1 == m for n, m in zip(d["path"], d["path"][1:]))
write(data)
