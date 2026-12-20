"""Build race-cheats.html: run ../day20.py on the example and on the real input and inject the map with day20.py's path order.
The page counts the cheats itself (every pair of track cells within the cheat's reach) and checks
the totals against day20.py's answers, and the example against the puzzle's lists.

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
SCRIPT = os.path.join(DAY_DIR, "day20.py")


def solve(input_path):
    """Run day20.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "race-cheats.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def dataset(name, path, saving):
    ns, printed = solve(path)
    # the example's lists go down to savings of 2 (part 1) and 50 (part 2), not 100
    got = [ns["cheats"](2, saving[0]), ns["cheats"](20, saving[1])]
    if name == "input":
        assert [str(g) for g in got] == [printed["Part 1"], printed["Part 2"]]
    else:
        assert got == [44, 285]  # the puzzle's lists of cheats add up to these
    print(name, len(ns["path"]), "track cells", got)
    return {"name": name, "rows": [l.strip() for l in open(path) if l.strip()], "path": [list(map(int, p)) for p in ns["path"]],
            "saving": saving, "answers": got}


write({"example": dataset("example", os.path.join(DAY_DIR, "test.txt"), [2, 50]),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"), [100, 100])})
