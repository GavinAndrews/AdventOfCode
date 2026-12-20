"""Build balance-bots.html: every bot firing in order, the chips it hands on, the bot that compares 61 with 17, and the outputs
at the end.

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
SCRIPT = os.path.join(DAY_DIR, "day10.py")


def solve(input_path):
    """Run day10.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "balance-bots.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day10.kt), and there is no Kotlin compiler here, so this build repeats it in
# Python: each bot waits until it holds two chips, then gives the lower to one target and the higher to
# another (a bot or an output bin). Part 1 is the bot that compares chips 61 and 17 (2 and 5 in the
# example); part 2 multiplies the chips in outputs 0, 1 and 2. For the page it records each firing in
# order, and a generation for each bot: one more than the latest generation that handed it a chip.
import re
from collections import deque


def read_rules(name):
    lines = open(os.path.join(DAY_DIR, name)).read().splitlines()
    held, rules = {}, {}
    for l in lines:
        if l.startswith("value"):
            v, b = map(int, re.findall(r"\d+", l))
            held.setdefault(b, []).append(v)
        elif l.strip():
            b, lk, ln, hk, hn = re.match(r"bot (\d+) gives low to (\w+) (\d+) and high to (\w+) (\d+)", l).groups()
            rules[int(b)] = ((lk, int(ln)), (hk, int(hn)))
    return held, rules


def run(held, rules, pair):
    held = {b: v[:] for b, v in held.items()}
    gen = {b: 0 for b in held}
    out, fires, q = {}, [], deque(b for b, v in held.items() if len(v) == 2)
    while q:
        b = q.popleft()
        lo, hi = sorted(held.pop(b))
        fires.append({"bot": b, "lo": lo, "hi": hi, "to": [list(rules[b][0]), list(rules[b][1])], "gen": gen[b]})
        for (kind, n), v in zip(rules[b], (lo, hi)):
            if kind == "output":
                out[n] = v
            else:
                held.setdefault(n, []).append(v)
                gen[n] = max(gen.get(n, 0), gen[b] + 1)
                if len(held[n]) == 2:
                    q.append(n)
    who = next(f["bot"] for f in fires if [f["lo"], f["hi"]] == sorted(pair))
    return fires, out, who


def dataset(name, pair, label):
    held, rules = read_rules(name)
    fires, out, who = run(held, rules, pair)
    return {"label": label, "pair": sorted(pair), "start": {str(b): v for b, v in held.items()}, "fires": fires,
            "outputs": {str(k): v for k, v in sorted(out.items())}, "answers": [who, out[0] * out[1] * out[2]]}


data = {"example": dataset("test.txt", (5, 2), "Example"), "input": dataset("input.txt", (61, 17), "Your input")}
assert data["example"]["answers"] == [2, 30] and data["input"]["answers"] == [73, 3965]
write(data)
