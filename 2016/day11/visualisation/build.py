"""Build radioisotope-thermoelectric-generators.html: the building floor by floor, every item carried up along the shortest plan, and how many states the
search meets at each depth.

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
SCRIPT = os.path.join(DAY_DIR, "day11.py")


def solve(input_path):
    """Run day11.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "radioisotope-thermoelectric-generators.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day11.kt), and there is no Kotlin compiler here, so this build repeats it in
# Python: a breadth-first search over buildings. A building is the elevator's floor plus, for each
# element, the floors of its chip and generator; like the Kotlin's simplify(), elements are
# interchangeable, so the state sorts those (chip, generator) pairs. A floor is unsafe when it has a
# chip without its own generator and any other generator. Each move takes one or two items up or down
# one floor. Part 2 adds elerium and dilithium chips and generators to the first floor.
import re
from collections import deque
from itertools import combinations


def read_floors(name, extra=()):
    items, names = [], {}
    for f, line in enumerate(open(os.path.join(DAY_DIR, name))):
        for el, kind in re.findall(r"(\w+)(-compatible microchip| generator)", line):
            items.append((el, "G" if kind == " generator" else "M", f))
    for el in extra:
        items += [(el, "G", 0), (el, "M", 0)]
    els = list(dict.fromkeys(i[0] for i in items))
    pos = {(el, k): f for el, k, f in items}
    return els, [[pos[(el, "M")], pos[(el, "G")]] for el in els]


def safe(pairs):
    gens = {g for _, g in pairs}
    return all(m == g or m not in gens for m, g in pairs)


def key(e, pairs):
    return e, tuple(sorted(map(tuple, pairs)))


def search(pairs):
    start, n = (0, [list(p) for p in pairs]), len(pairs)
    seen, q, parent, depth = {key(*start): None}, deque([start]), {}, [1]
    while q:
        e, ps = q.popleft()
        d = len(path_of(parent, key(e, ps)))
        if all(m == 3 and g == 3 for m, g in ps):
            return path_of(parent, key(e, ps))[::-1], depth
        here = [(i, j) for i in range(n) for j in range(2) if ps[i][j] == e]
        moves = list(combinations(here, 2)) + [(h,) for h in here]
        for ne in (e + 1, e - 1):
            if not 0 <= ne <= 3:
                continue
            for mv in moves:
                nps = [p[:] for p in ps]
                for i, j in mv:
                    nps[i][j] = ne
                k = key(ne, nps)
                if k in seen or not safe(nps):
                    continue
                seen[k] = 1
                parent[k] = (key(e, ps), (e, ps), (ne, nps), mv)
                while len(depth) <= d + 1:
                    depth.append(0)
                depth[d + 1] += 1
                q.append((ne, nps))


def path_of(parent, k):
    out = []
    while k in parent:
        out.append(k)
        k = parent[k][0]
    return out


def replay(pairs, keys):
    # The search state forgets which element is which, so rebuild the plan with real names: for each
    # step, find a move from the current building whose state matches the next one on the path.
    e, ps, frames = 0, [list(p) for p in pairs], []
    frames.append({"e": e, "ps": [p[:] for p in ps], "moved": []})
    n = len(ps)
    for k in keys:
        ne = k[0]
        here = [(i, j) for i in range(n) for j in range(2) if ps[i][j] == e]
        for mv in list(combinations(here, 2)) + [(h,) for h in here]:
            nps = [p[:] for p in ps]
            for i, j in mv:
                nps[i][j] = ne
            if key(ne, nps) == k:
                e, ps = ne, nps
                frames.append({"e": e, "ps": [p[:] for p in ps], "moved": [list(x) for x in mv]})
                break
        else:
            raise AssertionError("replay")
    return frames


def dataset(name, extra, label):
    els, pairs = read_floors(name, extra)
    keys, depth = search(pairs)
    frames = replay(pairs, keys)
    return {"label": label, "elements": els, "frames": frames, "depth": depth, "answer": len(frames) - 1,
            "states": sum(depth)}


data = {"example": dataset("test.txt", (), "Example"), "input": dataset("input.txt", (), "Part 1"),
        "input2": dataset("input.txt", ("elerium", "dilithium"), "Part 2: + elerium and dilithium")}
assert [data[k]["answer"] for k in ("example", "input", "input2")] == [11, 31, 55]
for v in data.values():
    assert all(safe(f["ps"]) for f in v["frames"])
write(data)
