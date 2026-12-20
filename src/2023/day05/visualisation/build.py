"""Build almanac.html: run ../day05.py on the example and on the real input and inject the seeds and maps with the seed
ranges after every map (from its map_ranges) and its two printed answers. The page draws each stage
as a number line and re-runs the range splitting itself to check both answers.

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
SCRIPT = os.path.join(DAY_DIR, "day05.py")


def solve(input_path):
    """Run day05.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "almanac.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def dataset(name, path):
    ns, printed = solve(path)
    got = [int(printed["Part 1"]), int(printed["Part 2"])]
    if name == "example":
        assert got == [35, 46], got
    stages = []
    for ranges in ([(s, s + 1) for s in ns["seeds"]], [(s, s + n) for s, n in zip(ns["seeds"][::2], ns["seeds"][1::2])]):
        st = [sorted(ranges)]
        for lines in ns["maps"]:
            ranges = ns["map_ranges"](ranges, lines)
            st.append(sorted(ranges))
        stages.append([[list(r) for r in s] for s in st])
        assert min(a for a, _ in ranges) == got[len(stages) - 1]
    names = [b.split(" map")[0] for b in ns["blocks"][1:]]
    print(name, got, [len(s) for s in stages[1]])
    return {"name": name, "seeds": ns["seeds"], "maps": [[list(l) for l in m] for m in ns["maps"]], "names": names,
            "stages": stages, "answers": got}


write({"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))})
