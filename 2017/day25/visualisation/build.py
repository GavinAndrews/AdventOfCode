"""Build the-halting-problem.html: the Turing machine's rules, its tape step by step on the example, and the input's tape growing over
12 million steps.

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
SCRIPT = os.path.join(DAY_DIR, "day25.py")


def solve(input_path):
    """Run day25.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "the-halting-problem.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day25.py's read_blueprint() and run(); run()'s trace hook sees the cursor, state and tape before
# every step, which gives the example's frames and, for the input, the state counts and 240 tape snapshots.
from collections import Counter

fns = runpy.run_path(SCRIPT)


def dataset(name, snaps=None):
    start, steps, rules = fns["read_blueprint"](os.path.join(DAY_DIR, name))
    frames, states, shots = [], Counter(), []
    every = steps // snaps if snaps else 0
    n = [0]

    def trace(pos, state, ones):
        k = n[0]
        n[0] += 1
        states[state] += 1
        if not snaps:
            frames.append([pos, state, sorted(ones)])
        elif k % every == 0:
            shots.append([k, pos, len(ones), sorted(ones)])

    checksum = fns["run"](start, steps, rules, trace)
    out = {"start": start, "steps": steps, "rules": [[s, v, *rules[s, v]] for s, v in sorted(rules)], "states": dict(states), "answer": checksum}
    if snaps:
        lo = min(min(o) for *_, o in shots if o)
        hi = max(max(o) for *_, o in shots if o)
        bins = 480
        width = (hi - lo + 1) / bins
        out["span"] = [lo, hi]
        out["shots"] = []
        for k, pos, cnt, o in shots:
            dens = [0] * bins
            for p in o:
                dens[min(bins - 1, int((p - lo) / width))] += 1
            out["shots"].append([k, pos, cnt, "".join(str(min(9, round(9 * d / width))) for d in dens)])
    else:
        out["frames"] = frames
    return out


data = {"example": dataset("test.txt"), "input": dataset("input.txt", snaps=240)}
assert data["example"]["answer"] == 3 and data["input"]["answer"] == 3362
print(data["input"]["span"], data["input"]["states"])
write(data)
