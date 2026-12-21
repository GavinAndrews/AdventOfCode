"""Build immune-system-simulator.html: the immune system and the infection fighting round by round, and the search for the smallest boost
that lets the reindeer survive.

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
SCRIPT = os.path.join(DAY_DIR, "day24.py")


def solve(input_path):
    """Run day24.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "immune-system-simulator.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day24.py's read_groups() and fight() with a trace (every group's units after each round),
# for the plain fight and for each boost tried upwards from 0 until the immune system wins.
fns = runpy.run_path(SCRIPT)


def dataset(name):
    gs = fns["read_groups"](os.path.join(DAY_DIR, name))
    groups = [{"id": g.id, "side": g.side, "n": g.n, "hp": g.hp, "dmg": g.dmg, "type": g.dtyp, "init": g.init,
               "weak": sorted(g.weak), "immune": sorted(g.immune)} for g in gs]
    rounds = []
    winner, left = fns["fight"](gs, 0, rounds)
    assert winner != "immune" and sum(rounds[-1]) == left
    tries, boost = [], 0
    while True:
        rounds_b = []
        w, left_b = fns["fight"](gs, boost, rounds_b)
        tries.append([boost, w, left_b, len(rounds_b) - 1])
        if w == "immune":
            break
        boost += 1
    assert (boost, left_b) == fns["smallest_boost"](gs)
    return {"groups": groups, "rounds": rounds, "boost": boost, "boostRounds": rounds_b, "tries": tries,
            "answers": [left, left_b]}


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"][0] == 5216
assert data["input"]["answers"] == [21765, 5522], data["input"]["answers"]
print({k: (v["answers"], v["boost"], len(v["rounds"]) - 1, len(v["boostRounds"]) - 1) for k, v in data.items()})
write(data)
