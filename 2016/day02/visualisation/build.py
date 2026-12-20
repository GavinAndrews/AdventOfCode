"""Build bathroom-security.html: the finger moving over each keypad, the keys it presses, and how often it rests on each key.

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
SCRIPT = os.path.join(DAY_DIR, "day02.py")


def solve(input_path):
    """Run day02.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "bathroom-security.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day2.kt), and there is no Kotlin compiler here, so this build repeats it in
# Python: start on 5, follow each line's U/D/L/R moves, ignoring any that would leave the keypad, and
# press the key reached at the end of the line. Part 1 uses the 3 x 3 keypad, part 2 the diamond.
PADS = {"p1": ["123", "456", "789"], "p2": ["  1  ", " 234 ", "56789", " ABC ", "  D  "]}
STEP = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}


def walk(lines, pad):
    key = {(x, y): ch for y, row in enumerate(pad) for x, ch in enumerate(row) if ch != " "}
    pos = next(p for p, ch in key.items() if ch == "5")
    path, presses = [list(pos)], []
    for line in lines:
        for ch in line:
            dx, dy = STEP[ch]
            nxt = (pos[0] + dx, pos[1] + dy)
            if nxt in key:
                pos = nxt
            path.append(list(pos))
        presses.append(len(path) - 1)
    return {"pad": pad, "path": path, "presses": presses, "code": "".join(key[tuple(path[i])] for i in presses)}


def dataset(name, label):
    lines = [l.strip() for l in open(os.path.join(DAY_DIR, name)) if l.strip()]
    return {"label": label, "lines": [len(l) for l in lines], "p1": walk(lines, PADS["p1"]), "p2": walk(lines, PADS["p2"])}


data = {"example": dataset("test.txt", "Example"), "input": dataset("input.txt", "Your input")}
assert data["example"]["p1"]["code"] == "1985" and data["example"]["p2"]["code"] == "5DB3"
assert data["input"]["p1"]["code"] == "18843" and data["input"]["p2"]["code"] == "67BB9"
write(data)
