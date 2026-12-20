"""Build beacons.html: run ../day19.py on the example and on the real input, and inject into
template.html the assembled map (every beacon and scanner in scanner 0's frame), the order the
scanners were placed in and which placed scanner each was matched against, and the matrix of
shared pair distances (step 2's fingerprint) for every pair of scanners.

The build re-runs day19.py's breadth-first search with its own match() and fingerprint() to
record the order and parents, and checks the positions agree with day19.py's. It also checks
step 2's filter loses nothing: no pair of scanners below 66 shared distances overlaps.

Run from anywhere:  python build.py
"""
import contextlib
import io
import json
import os
import runpy
import shutil
import tempfile
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
SCRIPT = os.path.join(DAY_DIR, "day19.py")


def solve(input_path):
    """Run day19.py on input_path (it reads input.txt from the current directory)."""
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
    printed = dict(line.split(": ") for line in out.getvalue().splitlines())
    return ns, [int(printed["Part 1"]), int(printed["Part 2"])]


def axes(rotation):
    """How scanner 0's axes read in this scanner's terms, e.g. ['-y', '+x', '+z']."""
    p, s = rotation
    return [("+" if s[k] > 0 else "-") + "xyz"[p[k]] for k in range(3)]


def dataset(name, input_path):
    ns, answers = solve(input_path)
    scanners, n = ns["scanners"], len(ns["scanners"])
    prints = [ns["fingerprint"](s) for s in scanners]
    shared = [[0] * n for _ in range(n)]
    for i, j in combinations(range(n), 2):
        shared[i][j] = shared[j][i] = sum((prints[i] & prints[j]).values())

    # The same breadth-first search as assemble(), recording who matched whom.
    placed, positions, rot = {0: scanners[0]}, {0: (0, 0, 0)}, {0: ns["ROTATIONS"][0]}
    order, parent, queue, tried = [0], {0: -1}, [0], set()
    while queue:
        ref = queue.pop(0)
        for i in range(n):
            if i in placed or (ref, i) in tried:
                continue
            tried.add((ref, i))
            if shared[ref][i] < 66:
                continue
            found = ns["match"](placed[ref], scanners[i])
            if found:
                placed[i], positions[i] = found
                rot[i] = next(r for r in ns["ROTATIONS"]
                              if [tuple(a + b for a, b in zip(ns["rotate"](q, r), positions[i])) for q in scanners[i]] == placed[i])
                order.append(i)
                parent[i] = ref
                queue.append(i)
    assert positions == ns["positions"], "replayed search disagrees with day19.py"

    # Which pairs really overlap (12 beacons line up), checked for every pair, filtered or not.
    overlap = [[False] * n for _ in range(n)]
    for i, j in combinations(range(n), 2):
        if ns["match"](placed[i], placed[j]):
            overlap[i][j] = overlap[j][i] = True
            assert shared[i][j] >= 66
    beacons = sorted(ns["beacons"])
    assert len(beacons) == answers[0]
    seen_by = []
    for b in beacons:  # a beacon is seen by the scanners within 1000 of it on every axis
        seen_by.append([i for i in range(n) if all(abs(b[k] - positions[i][k]) <= 1000 for k in range(3))])
    for i in range(n):
        assert sum(i in s for s in seen_by) == len(scanners[i])
    far = max(combinations(range(n), 2),
              key=lambda p: sum(abs(a - b) for a, b in zip(positions[p[0]], positions[p[1]])))
    assert sum(abs(a - b) for a, b in zip(positions[far[0]], positions[far[1]])) == answers[1]
    print(f"{name}: {n} scanners, {len(beacons)} beacons, {sum(map(sum, overlap)) // 2} overlapping pairs, "
          f"{sum(shared[i][j] >= 66 for i, j in combinations(range(n), 2))} pairs pass the filter; "
          f"furthest: scanners {far[0]} and {far[1]}, {answers[1]}")
    return {"name": name, "positions": [positions[i] for i in range(n)], "order": order,
            "parent": [parent[i] for i in range(n)], "axes": [axes(rot[i]) for i in range(n)],
            "reported": [len(s) for s in scanners], "beacons": beacons, "seenBy": seen_by,
            "shared": shared, "overlap": overlap, "far": list(far), "answers": answers}


data = {"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
        "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))}

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "beacons.html")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("wrote", out, f"({os.path.getsize(out):,} bytes)")
