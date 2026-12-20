"""Build leonardos-monorail.html: the assembunny program, how often each line runs, and register a growing through the Fibonacci
numbers.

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
SCRIPT = os.path.join(DAY_DIR, "day12.py")


def solve(input_path):
    """Run day12.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "leonardos-monorail.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day12.kt), and there is no Kotlin compiler here, so this build repeats it in
# Python: an interpreter for cpy / inc / dec / jnz over registers a-d. Part 1 starts with c = 0, part
# 2 with c = 1. For the page it counts how often each line runs, and records the registers each time
# the outer loop starts (line 10, "cpy a c"), which shows a and b stepping through the Fibonacci numbers.
def read_program(name):
    return [l.split() for l in open(os.path.join(DAY_DIR, name)) if l.strip()]


def run(prog, c=0, mark=None):
    reg = {"a": 0, "b": 0, "c": c, "d": 0}
    val = lambda x: reg[x] if x in reg else int(x)
    pc, counts, marks = 0, [0] * len(prog), []
    while 0 <= pc < len(prog):
        op, *args = prog[pc]
        counts[pc] += 1
        if pc == mark:
            marks.append([reg["a"], reg["b"], reg["d"]])
        if op == "cpy":
            reg[args[1]] = val(args[0])
        elif op == "inc":
            reg[args[0]] += 1
        elif op == "dec":
            reg[args[0]] -= 1
        elif op == "jnz" and val(args[0]):
            pc += val(args[1])
            continue
        pc += 1
    return reg, counts, marks


def dataset(prog, c, label, mark):
    reg, counts, marks = run(prog, c, mark)
    return {"label": label, "c": c, "program": [" ".join(p) for p in prog], "counts": counts,
            "marks": marks, "regs": reg, "answer": reg["a"]}


ex, inp = read_program("test.txt"), read_program("input.txt")
assert inp[9] == ["cpy", "a", "c"]
data = {"example": dataset(ex, 0, "Example", None), "input": dataset(inp, 0, "Part 1: c = 0", 9),
        "input2": dataset(inp, 1, "Part 2: c = 1", 9)}
assert data["example"]["answer"] == 42 and data["input"]["answer"] == 318007 and data["input2"]["answer"] == 9227661
fib = [0, 1]
while len(fib) < 40:
    fib.append(fib[-1] + fib[-2])
assert data["input"]["answer"] - 14 * 14 == fib[28] and data["input2"]["answer"] - 14 * 14 == fib[35]
write(data)
