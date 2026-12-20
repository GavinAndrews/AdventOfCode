"""Build spiral-memory.html: the spiral of squares out to the input number, its Manhattan path home, and the spiral of running
sums.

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
    out = os.path.join(HERE, "spiral-memory.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day3.kt), and there is no Kotlin compiler here, so this build repeats its
# walk in Python: from square 1 at (0, 0), turn left whenever the square to the left is empty, and
# step on. Part 1 is the Manhattan distance of square N; part 2 writes into each square the sum of
# its (up to 8) neighbours already written, and wants the first sum larger than N. The examples and
# answers are Day3Test.kt's.
LEFT = {(1, 0): (0, 1), (0, 1): (-1, 0), (-1, 0): (0, -1), (0, -1): (1, 0)}


def walk(n):
    pos, d = (0, 0), (0, -1)
    seen = {pos}
    sums = {pos: 1}
    first_big = None
    out = [[0, 0, 1]]
    for v in range(2, n + 1):
        l = LEFT[d]
        if (pos[0] + l[0], pos[1] + l[1]) not in seen:
            d = l
        pos = (pos[0] + d[0], pos[1] + d[1])
        seen.add(pos)
        if first_big is None:
            s = sum(sums.get((pos[0] + dx, pos[1] + dy), 0) for dx in (-1, 0, 1) for dy in (-1, 0, 1))
            sums[pos] = s
            out.append([pos[0], pos[1], s])
            if s > n:
                first_big = s
    return pos, first_big, out


def dataset(n):
    pos, big, sums = walk(n)
    if big is None:  # the small examples end before a sum gets past n; carry on just for part 2
        pos2, big, sums = walk(10 ** 6)
        sums = sums[:next(i for i, s in enumerate(sums) if s[2] > n) + 1]
        big = sums[-1][2]
    return {"n": n, "pos": list(pos), "sums": sums, "answers": [abs(pos[0]) + abs(pos[1]), big]}


data = {"example": dataset(1), "example2": dataset(12), "example3": dataset(23), "example4": dataset(1024)}
assert [data[k]["answers"][0] for k in data] == [0, 3, 2, 31]
data["input"] = dataset(int(open(os.path.join(DAY_DIR, "input.txt")).read()))
assert data["input"]["answers"] == [430, 312453]
write(data)
