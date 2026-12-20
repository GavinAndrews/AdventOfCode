"""Build safe-cracking.html: the assembunny program rewriting itself with tgl, and register a climbing to a! plus a constant.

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
    out = os.path.join(HERE, "safe-cracking.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day23.py's read_program() and run(); run()'s trace hook reports every step: the program
# counter, the registers after it, what kind of step it was (an instruction, or the multiply shortcut),
# and for tgl the line it toggled.
fns = runpy.run_path(SCRIPT)
KIND = {"cpy": 0, "inc": 1, "dec": 2, "jnz": 3, "tgl": 4, "multiply": 5}


def dataset(name, a, label):
    prog = fns["read_program"](os.path.join(DAY_DIR, name))
    pcs, avals, kinds, toggles = [], [], [], []

    def trace(pc, reg, kind, target):
        if kind == "tgl" and target is not None and 0 <= target < len(prog):
            toggles.append([len(pcs), target])
        pcs.append(pc)
        avals.append(reg["a"])
        kinds.append(KIND[kind])

    ans = fns["run"](prog, a, trace)
    return {"label": label, "a0": a, "program": [" ".join(l) for l in prog], "pcs": pcs, "avals": avals,
            "kinds": kinds, "toggles": toggles, "answer": ans}


data = {"example": dataset("test.txt", 0, "Example"), "input": dataset("input.txt", 7, "Part 1: a = 7"),
        "input2": dataset("input.txt", 12, "Part 2: a = 12")}
assert data["example"]["answer"] == 3 and data["input"]["answer"] == 13685 and data["input2"]["answer"] == 479010245
print({k: len(v["pcs"]) for k, v in data.items()})
write(data)
