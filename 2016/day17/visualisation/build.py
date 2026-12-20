"""Build two-steps-forward.html: the 4 x 4 vault rooms, the shortest and longest paths through them, and how many paths stay open at
each depth.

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
SCRIPT = os.path.join(DAY_DIR, "day17.py")


def solve(input_path):
    """Run day17.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "two-steps-forward.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day17.kt), and there is no Kotlin compiler here, so this build repeats its
# breadth-first search in Python: a room's doors (up, down, left, right) are open when the first four
# hex digits of md5(passcode + path so far) are b-f. Part 1 is the shortest path to the vault at
# (3, 3), part 2 the length of the longest. The examples and answers are Day17Test.kt's.
import hashlib
from collections import deque

MOVES = [("U", 0, -1), ("D", 0, 1), ("L", -1, 0), ("R", 1, 0)]


def search(seed):
    q = deque([(0, 0, "")])
    shortest, longest, alive, arrive = None, "", {}, {}
    while q:
        x, y, path = q.popleft()
        alive[len(path)] = alive.get(len(path), 0) + 1
        if (x, y) == (3, 3):
            shortest = shortest or path
            longest = path if len(path) > len(longest) else longest
            arrive[len(path)] = arrive.get(len(path), 0) + 1
            continue
        h = hashlib.md5((seed + path).encode()).hexdigest()
        for (d, dx, dy), ch in zip(MOVES, h[:4]):
            if ch in "bcdef" and 0 <= x + dx < 4 and 0 <= y + dy < 4:
                q.append((x + dx, y + dy, path + d))
    depth = max(alive)
    return {"seed": seed, "shortest": shortest, "longest": longest,
            "alive": [alive.get(i, 0) for i in range(depth + 1)], "arrive": [arrive.get(i, 0) for i in range(depth + 1)],
            "answers": [shortest, len(longest)],
            "doors": {k: [hashlib.md5((seed + p[:i]).encode()).hexdigest()[:4] for i in range(len(p))] for k, p in (("short", shortest), ("long", longest))}}


EX = [("ihgpwlah", "DDRRRD", 370), ("kglvqrro", "DDUDRLRRUDRD", 492), ("ulqzkmiv", "DRURDRUDDLLDLUURRDULRLDUUDDDRR", 830)]
data = {}
for i, (seed, p1, p2) in enumerate(EX):
    data["example" if i == 0 else f"example{i + 1}"] = d = search(seed)
    assert d["answers"] == [p1, p2]
data["input"] = search(open(os.path.join(DAY_DIR, "input.txt")).read().strip())
assert data["input"]["answers"] == ["DDRRULRDRD", 536]
write(data)
