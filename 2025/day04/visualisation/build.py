"""Build paper-rolls.html: run ../day04.py on the example and on the real input, then peel the rolls round by round (every roll
with fewer than four neighbouring rolls goes at once) and inject the round each roll is removed in.
Round 1 is part 1 and the total peeled is part 2, both checked against day04.py (its k-core).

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
SCRIPT = os.path.join(DAY_DIR, "day04.py")


def solve(input_path):
    """Run day04.py on input_path (it reads input.txt from the current directory).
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
    printed = dict(line.split(": ", 1) for line in lines if line.startswith("Part"))
    printed["lines"] = lines
    return ns, printed


def write(data):
    with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
        html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
    out = os.path.join(HERE, "paper-rolls.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def dataset(name, path):
    ns, printed = solve(path)
    G = ns["G"].copy()
    removed_in = {}
    k = 0
    while True:
        k += 1
        weak = [n for n, d in G.degree if d < 4]
        if not weak:
            break
        for n in weak:
            removed_in[n] = k
        G.remove_nodes_from(weak)
    counts = [sum(1 for v in removed_in.values() if v == r) for r in range(1, k)]
    assert str(counts[0]) == printed["Part 1"] and str(len(removed_in)) == printed["Part 2"]
    assert set(G) == set(ns["core"])
    print(name, len(ns["rolls"]), "rolls,", k - 1, "rounds")
    grid = ns["grid"]
    rounds = [[removed_in.get((r, c), 0) if ch == "@" else -1 for c, ch in enumerate(row)] for r, row in enumerate(grid)]
    return {"name": name, "rounds": rounds, "counts": counts, "answers": [counts[0], len(removed_in)]}


write({"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))})
