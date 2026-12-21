"""Build a-regular-map.html: the map the route regex builds, each room shaded by how many doors away it is, spreading out from
the start.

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
    printed = dict(line.split(": ", 1) for line in lines if line.startswith("Part") and ": " in line)
    printed["lines"] = lines
    return ns, printed


def write(data):
    with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
        html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
    out = os.path.join(HERE, "a-regular-map.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day20.py's locate_doors() (the walk of the regex) and search() (the
# door counts), and exports the rooms, the doors and each room's distance.
fns = runpy.run_path(SCRIPT)


def dataset(name):
    text = open(os.path.join(DAY_DIR, name)).readline().strip()
    doors = fns["locate_doors"](text)
    dist = fns["search"](doors)
    rooms = sorted(dist)
    x0, y0 = min(x for x, _ in rooms), min(y for _, y in rooms)
    index = {r: i for i, r in enumerate(rooms)}
    edges = sorted({(min(index[(a, b)], index[(c, d)]), max(index[(a, b)], index[(c, d)])) for a, b, c, d in doors})
    far = max(dist.values())
    out = {"rooms": [[x - x0, y - y0, dist[(x, y)]] for x, y in rooms], "doors": [list(e) for e in edges],
           "start": [-x0, -y0], "answers": [far, sum(v >= 1000 for v in dist.values())]}
    if name.startswith("test"):
        out["regex"] = text
    return out


data = {f"example{i}" if i else "example": dataset(f"test{i + 1 if i else ''}.txt") for i in range(5)}
data = {"example": data["example"], **{f"example{i + 1}": data[f"example{i}"] for i in range(1, 5)}}
data["input"] = dataset("input.txt")
assert [data[k]["answers"][0] for k in ("example", "example2", "example3", "example4", "example5")] == [3, 10, 18, 23, 31]
assert data["input"]["answers"] == [3656, 8430], data["input"]["answers"]
print({k: (v["answers"], len(v["rooms"]), len(v["doors"])) for k, v in data.items()})
write(data)
