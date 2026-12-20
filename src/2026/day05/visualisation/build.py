"""Build microwave.html: run ../day05.py on the example and on the real input, and record for every display value the fewest
presses that reach it and the press that got there first (a breadth-first search with day05.py's own
buttons), for part 1 (at most three presses, no limit on size) and part 2 (any number of presses,
four digits at most). The sums are checked against day05.py's reachable() and reachable_any().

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
    out = os.path.join(HERE, "microwave.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def search(buttons, max_presses=None, max_value=None):
    """value -> [presses, previous value, button index], breadth first from 0."""
    seen = {0: [0, None, None]}
    layer = [0]
    depth = 0
    while layer and (max_presses is None or depth < max_presses):
        depth += 1
        nxt = []
        for v in layer:
            for b, button in enumerate(buttons):
                w = button.press(v)
                if max_value is not None and w > max_value:
                    continue  # the press does nothing
                if w not in seen:
                    seen[w] = [depth, v, b]
                    nxt.append(w)
        layer = nxt
    return seen


def dataset(name, path, text):
    ns, printed = solve(path)
    buttons = ns["parse_buttons"](text)
    p1 = search(buttons, max_presses=3)
    p2 = search(buttons, max_value=9999)
    assert set(p1) == ns["reachable"](buttons, 3) and set(p2) == ns["reachable_any"](buttons)
    if name == "input":
        assert [str(sum(p1)), str(sum(p2))] == printed["lines"][-2:]
    print(name, len(p1), sum(p1), len(p2), sum(p2), "deepest", max(d for d, _, _ in p2.values()))
    return {"name": name, "buttons": [b.label() for b in buttons],
            # part 1: [value, presses, previous value, button] (values can pass 9999)
            "p1": [[k, *v] for k, v in sorted(p1.items())],
            # part 2: per display value 0..9999, presses (-1 if never shown), previous value, button
            "p2": [[p2[v][i] if v in p2 else -1 for v in range(10000)] for i in range(3)],
            "sums": [sum(p1), sum(p2)]}


with open(os.path.join(DAY_DIR, "input.txt")) as f:
    real = f.read()
write({"example": dataset("example", os.path.join(DAY_DIR, "input.txt"), "[9] [*9] [/2] [1->9] [oct] [bksp]"),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"), real)})
