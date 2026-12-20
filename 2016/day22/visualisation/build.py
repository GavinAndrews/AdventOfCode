"""Build grid-computing.html: the storage grid's nodes, its walls of huge nodes, and every move of the empty node walking the goal
data home.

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
SCRIPT = os.path.join(DAY_DIR, "day22.py")


def solve(input_path):
    """Run day22.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "grid-computing.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day22.py's read_nodes(), part1(), walls_of() and part2(); part2() gives the empty node's path
# to beside the goal, and this replays the rest of the moves the same way the formula counts them.
fns = runpy.run_path(SCRIPT)


def dataset(name):
    nodes = fns["read_nodes"](os.path.join(DAY_DIR, name))
    n2, path = fns["part2"](nodes)
    x_max, y_max = max(x for x, _ in nodes), max(y for _, y in nodes)
    goal = (x_max, 0)
    moves = [[list(p), list(goal)] for p in path]
    e, g = path[-1], goal
    e, g = g, e  # the first swap
    moves.append([list(e), list(g)])
    while g != (0, 0):
        gx = g[0]
        for step in [(gx + 1, 1), (gx, 1), (gx - 1, 1), (gx - 1, 0)]:
            moves.append([list(step), list(g)])
        e, g = g, (gx - 1, 0)
        moves.append([list(e), list(g)])
    assert len(moves) - 1 == n2
    walls = fns["walls_of"](nodes)
    empty = path[0]
    into_empty = sum(1 for p, (_, used, _) in nodes.items() if used and used <= nodes[empty][2])
    return {"w": x_max + 1, "h": y_max + 1,
            "used": [[nodes[x, y][1] for x in range(x_max + 1)] for y in range(y_max + 1)],
            "size": [[nodes[x, y][0] for x in range(x_max + 1)] for y in range(y_max + 1)],
            "walls": sorted([list(p) for p in walls]), "moves": moves, "into_empty": into_empty,
            "answers": [fns["part1"](nodes), n2]}


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"][1] == 7 and data["input"]["answers"] == [934, 207]
print(data["input"]["into_empty"])
write(data)
