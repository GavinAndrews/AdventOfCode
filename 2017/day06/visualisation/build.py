"""Build memory-reallocation.html: the memory banks being redistributed until a state repeats, and the loop it then goes round.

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
SCRIPT = os.path.join(DAY_DIR, "day06.py")


def solve(input_path):
    """Run day06.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "memory-reallocation.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day6.kt), and there is no Kotlin compiler here, so this build repeats its
# Memory.next() in Python: empty the fullest bank (lowest index on a tie) and hand its blocks out one
# at a time to the banks after it; stop when a state seen before comes round again.


def step(banks):
    banks = banks[:]
    i = max(range(len(banks)), key=lambda j: (banks[j], -j))
    v, banks[i] = banks[i], 0
    for k in range(v):
        banks[(i + 1 + k) % len(banks)] += 1
    return banks, i


def dataset(name):
    banks = [int(x) for x in open(os.path.join(DAY_DIR, name)).read().split()]
    seen, states, picked = {tuple(banks): 0}, [banks], []
    while True:
        banks, i = step(banks)
        picked.append(i)
        if tuple(banks) in seen:
            first = seen[tuple(banks)]
            break
        seen[tuple(banks)] = len(states)
        states.append(banks)
    states.append(banks)
    n = len(states) - 1
    return {"states": states, "picked": picked, "first": first, "answers": [n, n - first]}


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"] == [5, 4] and data["input"]["answers"] == [3156, 1610]
write(data)
