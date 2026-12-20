"""Build universal-orbit-map.html: the orbit map as a radial tree, every object's depth, and the transfers from YOU to SAN.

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
    out = os.path.join(HERE, "universal-orbit-map.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Builds day06.py's treelib tree for each map, then hands the page the parent of every object,
# the checksum (calculate_checksum) and, where YOU and SAN are on the map, the transfer route:
# up from YOU's parent to the nearest object both orbit, then down to SAN's parent.
import sys

sys.path.insert(0, DAY_DIR)
fns = runpy.run_path(SCRIPT)


def dataset(name):
    tree = fns["build_tree"](os.path.join(DAY_DIR, name))
    parent = {n.identifier: (tree.parent(n.identifier).identifier if tree.parent(n.identifier) else None)
              for n in tree.all_nodes()}
    out = {"root": tree.root, "parent": parent, "answers": [fns["calculate_checksum"](tree), None], "route": None}
    if "YOU" in parent and "SAN" in parent:
        up = list(tree.rsearch("YOU"))
        down = list(tree.rsearch("SAN"))
        common = next(n for n in up if n in set(down))
        route = up[1:up.index(common) + 1] + list(reversed(down[1:down.index(common)]))
        out["route"] = route
        out["answers"][1] = fns["calculate_santa_transfer"](tree)
        assert len(route) - 1 == out["answers"][1]
    return out


data = {"example": dataset("test.txt"), "example2": dataset("test2.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"][0] == 42 and data["example2"]["answers"][1] == 4
assert data["input"]["answers"] == [162816, 304], data["input"]["answers"]
print({k: v["answers"] for k, v in data.items()}, len(data["input"]["parent"]), "objects")
write(data)
