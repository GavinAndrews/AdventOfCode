"""Build amphipods.html: run ../day23.py on the example and on the real input, and inject into
template.html the cheapest route for each part: the starting burrow and every move (which
amphipod, from where, to where, the spaces it walks through, the energy).

The route comes from a Dijkstra search with day23.py's own moves() that also remembers where each
state came from; the build checks its cost equals day23.py's answers, and replays every move
against the rules (path clear, never stopping at a door, hallway amphipods only go home, rooms
entered only when ready) independently of moves().

Run from anywhere:  python build.py
"""
import contextlib
import heapq
import io
import json
import os
import runpy
import shutil
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
SCRIPT = os.path.join(DAY_DIR, "day23.py")
ENERGY = {"A": 1, "B": 10, "C": 100, "D": 1000}
DOORS = (2, 4, 6, 8)


def solve(input_path):
    """Run day23.py on input_path (it reads input.txt from the current directory)."""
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


def cells(state):
    """Every amphipod's place: (0, x) in the hallway, (depth + 1, door) in a room."""
    hall, rooms = state
    out = {(0, x): c for x, c in enumerate(hall) if c != "."}
    for i, room in enumerate(rooms):
        out.update({(d + 1, DOORS[i]): c for d, c in enumerate(room) if c != "."})
    return out


def route(ns, start):
    depth = len(start[1][0])
    goal = ("." * 11, tuple((k,) * depth for k in "ABCD"))
    best, prev, heap = {start: 0}, {}, [(0, start)]
    while heap:
        cost, state = heapq.heappop(heap)
        if state == goal:
            break
        if cost > best[state]:
            continue
        for move_cost, nxt in ns["moves"](state):
            if cost + move_cost < best.get(nxt, float("inf")):
                best[nxt] = cost + move_cost
                prev[nxt] = state
                heapq.heappush(heap, (cost + move_cost, nxt))
    path = [goal]
    while path[-1] != start:
        path.append(prev[path[-1]])
    path.reverse()

    out, total = [], 0
    for a, b in zip(path, path[1:]):
        ca, cb = cells(a), cells(b)
        (p,) = [q for q in ca if cb.get(q) != ca[q]]
        (q,) = [r for r in cb if ca.get(r) != cb[r]]
        kind = ca[p]
        walk = [(r, p[1]) for r in range(p[0] - 1, -1, -1)]
        step = 1 if q[1] > p[1] else -1
        walk += [(0, x) for x in range(p[1] + step, q[1] + step, step)] if q[1] != p[1] else []
        walk += [(r, q[1]) for r in range(1, q[0] + 1)]
        assert all(c not in ca for c in walk), "path blocked"
        assert not (q[0] == 0 and q[1] in DOORS), "stopped at a door"
        assert p[0] > 0 or q[0] > 0, "hallway to hallway"
        if q[0] > 0:
            room = b[1][DOORS.index(q[1])]
            assert q[1] == DOORS["ABCD".index(kind)] and all(c in "." + kind for c in room), "room not ready"
        cost = len(walk) * ENERGY[kind]
        assert best[b] - best[a] == cost
        total += cost
        out.append({"kind": kind, "from": list(p), "to": list(q), "walk": [list(p)] + [list(c) for c in walk], "cost": cost})
    return {"depth": depth, "start": [list(start[0]), [list(r) for r in start[1]]], "moves": out,
            "total": total, "states": len(best)}


def dataset(name, input_path):
    ns, answers = solve(input_path)
    lines = ns["lines"]
    parts = [route(ns, ns["parse"](lines)), route(ns, ns["parse"](lines[:3] + ns["UNFOLDED"] + lines[3:]))]
    assert [p["total"] for p in parts] == answers
    for k, p in enumerate(parts, 1):
        print(f"{name} part {k}: {len(p['moves'])} moves, energy {p['total']}, {p['states']} states reached")
    return {"name": name, "parts": parts, "answers": answers}


data = {"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
        "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))}

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "amphipods.html")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("wrote", out, f"({os.path.getsize(out):,} bytes)")
