"""Build perfectly-spherical-houses-in-a-vacuum.html: Santa's walk round the houses, and Santa with Robo-Santa taking turns, with how often each house is
visited.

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
SCRIPT = os.path.join(DAY_DIR, "day03.py")


def solve(input_path):
    """Run day03.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "perfectly-spherical-houses-in-a-vacuum.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day3.kt); this repeats its walk in Python and checks the Kotlin tests' values.
STEP = {"^": (0, 1), "v": (0, -1), "<": (-1, 0), ">": (1, 0)}


def houses(moves, sleighs=1):
    seen = {(0, 0)}
    for s in range(sleighs):
        x = y = 0
        for c in moves[s::sleighs]:
            dx, dy = STEP[c]
            x, y = x + dx, y + dy
            seen.add((x, y))
    return len(seen)


assert [houses(m) for m in (">", "^>v<", "^v^v^v^v^v")] == [2, 4, 2]  # Day3Test.testExamples
assert [houses(m, 2) for m in ("^v", "^>v<", "^v^v^v^v^v")] == [3, 3, 11]  # the puzzle's part 2 examples
moves = open(os.path.join(DAY_DIR, "input.txt")).read().strip()
assert houses(moves) == 2572 and houses(moves, 2) == 2631  # Day3Test.testPart1, testPart2
write({"example": {"moves": "^v^v^v^v^v", "answers": [houses("^v^v^v^v^v"), houses("^v^v^v^v^v", 2)]},
       "input": {"moves": moves, "answers": [houses(moves), houses(moves, 2)]}})
