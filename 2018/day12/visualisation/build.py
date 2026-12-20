"""Build subterranean-sustainability.html: the row of pots generation by generation, until the plants settle into a pattern that only slides
along.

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
    out = os.path.join(HERE, "subterranean-sustainability.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day12.py's read() and step() generation by generation until the shape repeats (the point
# part2() stops at), keeping each generation's plants; checks part1() and part2().
fns = runpy.run_path(SCRIPT)


def dataset(name):
    state, grows = fns["read"](os.path.join(DAY_DIR, name))
    gens = [sorted(state)]
    shape = None
    while True:
        new = fns["step"](state, grows)
        lo = min(new)
        new_shape = tuple(sorted(p - lo for p in new))
        gens.append(sorted(new))
        if new_shape == shape:
            shift = lo - min(state)
            break
        shape, state = new_shape, new
    # a few more generations to show the slide
    for _ in range(12):
        new = fns["step"](new, grows)
        gens.append(sorted(new))
    lines = [l.strip() for l in open(os.path.join(DAY_DIR, name)) if l.strip()]
    rules = [l.split(" => ")[0] for l in lines[1:] if l.endswith("#")]
    p1, p2 = fns["part1"](*fns["read"](os.path.join(DAY_DIR, name))), fns["part2"](*fns["read"](os.path.join(DAY_DIR, name)))
    settled = len(gens) - 13
    assert sum(gens[20]) == p1
    assert sum(gens[settled]) + (50_000_000_000 - settled) * shift * len(gens[settled]) == p2
    return {"gens": gens, "settled": settled, "shift": shift, "rules": rules, "answers": [p1, p2]}


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"][0] == 325 and data["input"]["answers"] == [3793, 4300000002414]
print({k: (v["answers"], v["settled"], v["shift"], len(v["gens"][-1])) for k, v in data.items()})
write(data)
