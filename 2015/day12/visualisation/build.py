"""Build jsabacusframework-io.html: the whole JSON document as an icicle chart, with every object that holds "red" and what it takes
away.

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
    out = os.path.join(HERE, "jsabacusframework-io.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import json

sol = runpy.run_path(SCRIPT)
total = sol["total"]


def icicle(doc):
    """Flatten the tree: [depth, start leaf, leaf count, kind, sum, red] per node; kind 0 list, 1 object, 2 number, 3 string."""
    nodes, leaves = [], [0]

    def walk(node, depth):
        i = len(nodes)
        nodes.append(None)
        start = leaves[0]
        if isinstance(node, list):
            kind, kids = 0, node
        elif isinstance(node, dict):
            kind, kids = 1, list(node.values())
        else:
            kind, kids = (2 if isinstance(node, int) else 3), []
        for k in kids:
            walk(k, depth + 1)
        if not kids:
            leaves[0] += 1
        red = int(kind == 1 and "red" in node.values())
        nodes[i] = [depth, start, leaves[0] - start, kind, total(node), red]

    walk(doc, 0)
    return nodes, leaves[0]


def dataset(doc, label):
    nodes, n = icicle(doc)
    return {"label": label, "nodes": nodes, "leaves": n, "answers": [total(doc), total(doc, True)]}


data = {"example": dataset(json.loads('[1,{"c":"red","b":2},3,{"d":"red","e":[1,2,3,4],"f":5},[1,"red",5]]'), "Example"),
        "input": dataset(json.load(open(os.path.join(DAY_DIR, "input.txt"))), "Your document")}
assert data["input"]["answers"] == [191164, 87842] and data["example"]["answers"] == [27, 10]
write(data)
