"""Build factory.html: run ../day10.py on the example and on the real input, and inject both
part 2 methods for every machine into template.html: the halving levels (which buttons are
pressed once at each level, and the targets left) and Gaussian elimination (the reduced
matrix, its free buttons and how many combinations of them were tried).

Run from anywhere:  python build.py
"""
import contextlib
import io
import json
import os
import runpy
import shutil
import tempfile
from math import prod

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
SCRIPT = os.path.join(DAY_DIR, "day10.py")


def solve(input_path):
    """Run day10.py on input_path (it reads input.txt from the current directory)."""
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
    printed = dict(line.split(": ") for line in out.getvalue().splitlines())
    return ns, [int(printed["Part 1"]), int(printed["Part 2"])]


def frac(v):
    return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"


def machine(ns, lights, buttons, joltage):
    presses = ns["halving_presses"](buttons, joltage)
    # The levels are the press counts in binary (day10.py step 7): bit k of a button's count
    # says whether it was in the set pressed once at level k.
    levels, target, k = [], list(joltage), 0
    while any(target):
        pressed = [j for j, x in enumerate(presses) if x >> k & 1]
        add = [sum(1 for j in pressed if i in buttons[j]) for i in range(len(joltage))]
        assert all(a <= t and (t - a) % 2 == 0 for a, t in zip(add, target))
        levels.append({"target": target, "pressed": pressed})
        target = [(t - a) // 2 for t, a in zip(target, add)]
        k += 1
    rows, pivots, free = ns["row_reduce"](buttons, joltage)
    bounds = [min(joltage[i] for i in buttons[f]) for f in free]
    elim = ns["elimination_presses"](buttons, joltage)
    assert sum(elim) == sum(presses)
    return {
        "lights": lights,
        "buttons": [list(b) for b in buttons],
        "joltage": list(joltage),
        "presses": presses,
        "levels": levels,
        "rref": [[frac(v) for v in row] for row in rows],
        "pivots": pivots,
        "free": free,
        "bounds": bounds,
        "tried": prod(b + 1 for b in bounds),
        "elim": elim,
        "part1": ns["fewest_presses"](lights, buttons),
    }


def dataset(name, input_path):
    ns, answers = solve(input_path)
    ms = [machine(ns, *m) for m in ns["machines"]]
    assert sum(sum(m["presses"]) for m in ms) == answers[1]
    assert sum(m["part1"] for m in ms) == answers[0]
    free = [len(m["free"]) for m in ms]
    print(f"{name}: {len(ms)} machines, part 2 {answers[1]:,}; free variables "
          + ", ".join(f"{k}: {free.count(k)}" for k in sorted(set(free)))
          + f"; {sum(m['tried'] for m in ms):,} combinations tried; "
          + f"{sum(m['presses'] != m['elim'] for m in ms)} machines where the two methods pick different presses")
    return {"name": name, "machines": ms, "answers": answers}


data = {
    "example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
    "input": dataset("input", os.path.join(DAY_DIR, "input.txt")),
}

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "factory.html")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("wrote", out, f"({os.path.getsize(out):,} bytes)")
