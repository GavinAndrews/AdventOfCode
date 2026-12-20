"""Build cryostasis.html: the droid's map of the ship, the items it picks up, and the security checkpoint's weight trials up
to the one that lets it through.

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
SCRIPT = os.path.join(DAY_DIR, "day25.py")


def solve(input_path):
    """Run day25.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "cryostasis.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# day25.py explores, prints everything it reads and then tries the item subsets without
# returning anything, so this replays its method with its Machine and records what happens:
#
# 1. Exploration: parse each room ("== Name ==", the doors, the items), take every item that
#    isn't on day25.py's list of bad ones, and walk to the nearest door not yet tried
#    (networkx shortest paths over the rooms seen so far), ending at the Security Checkpoint.
# 2. The checkpoint: for r = 0, 1, 2, ... items kept, drop the rest, step south onto the
#    pressure-sensitive floor, and pick the dropped ones back up if it throws the droid back.
#    The floor says whether the droid is lighter or heavier than it should be; the first
#    subset it accepts prints the password, the answer.
import itertools
import re

import networkx as nx

BAD = ['molten lava', 'escape pod', 'giant electromagnet', 'photons', 'infinite loop']
STEP = {'north': (0, -1), 'south': (0, 1), 'east': (1, 0), 'west': (-1, 0)}


def play(input_path):
    ns = runpy.run_path(SCRIPT)  # the Machine, without running the game
    m = ns["build_machine"](ns["build_memory"](input_path))
    inbox = []

    def send(cmd=None):
        if cmd is not None:
            inbox.extend(ord(c) for c in cmd + "\n")
        text = ""
        while True:
            m.run_to_halt_or_io(input_values=inbox, suspend_on_io=True)
            text += "".join(chr(o) for o in m.get_last_outputs_and_clear())
            if m.is_waiting_input() or m.suspended:
                return text

    def room(text):
        lines = text.split("\n")
        names = [l.strip("= ") for l in lines if l.startswith("== ")]
        def listed(head):
            if head not in lines:
                return []
            i = lines.index(head) + 1
            out = []
            while i < len(lines) and lines[i].startswith("- "):
                out.append(lines[i][2:]); i += 1
            return out
        return (names[-1] if names else None), listed("Doors here lead:"), listed("Items here:")

    g = nx.Graph()
    rooms, walk, items = {}, [], []
    text = send()
    name, doors, here = room(text)
    rooms[name] = {"xy": [0, 0], "doors": doors}
    pos, untried = name, {(name, d) for d in doors}
    walk.append(name)
    while True:
        for it in here:
            if it not in BAD:
                send("take " + it)
                items.append({"item": it, "room": pos, "step": len(walk) - 1})
        # nearest untried door (the checkpoint's south door is the floor: leave it for later)
        dist = nx.single_source_shortest_path(g, pos) if pos in g else {pos: [pos]}
        options = [(len(p), p, d) for (r, d) in untried for t, p in dist.items() if t == r
                   and not (r == "Security Checkpoint" and d == "south")]
        if not options:
            break
        _, path, d = min(options, key=lambda o: (o[0], o[2]))
        for u, v in zip(path, path[1:]):
            send(g.edges[u, v]["dir"][u]); walk.append(v)
        pos = path[-1]
        untried.discard((pos, d))
        text = send(d)
        name, doors, here = room(text)
        if name not in rooms:
            x, y = rooms[pos]["xy"]
            # the ship isn't a true grid: if the spot is taken, go further the same way
            taken = {tuple(r["xy"]) for r in rooms.values()}
            k = 1
            while (x + k * STEP[d][0], y + k * STEP[d][1]) in taken:
                k += 1
            rooms[name] = {"xy": [x + k * STEP[d][0], y + k * STEP[d][1]], "doors": doors}
            untried |= {(name, e) for e in doors}
        back = {"north": "south", "south": "north", "east": "west", "west": "east"}[d]
        untried.discard((name, back))
        g.add_edge(pos, name, dir={pos: d, name: back})
        pos = name
        walk.append(name)
    # back to the checkpoint


    path = nx.shortest_path(g, pos, "Security Checkpoint")
    for u, v in zip(path, path[1:]):
        send(g.edges[u, v]["dir"][u]); walk.append(v)

    held = [i["item"] for i in items]
    trials, password = [], None
    for r in range(len(held) + 1):
        for keep in itertools.combinations(held, r):
            drop = [i for i in held if i not in keep]
            for i in drop:
                send("drop " + i)
            text = send("south")
            verdict = "lighter" if "lighter" in text else "heavier" if "heavier" in text else "pass"
            trials.append([[held.index(i) for i in keep], verdict])
            if verdict == "pass":
                password = int(re.search(r"typing (\d+)", text).group(1))
                break
            for i in drop:
                send("take " + i)
        if password:
            break
    edges = [[u, v] for u, v in g.edges]
    return {"rooms": rooms, "edges": edges, "walk": walk, "items": items, "trials": trials, "answer": password}


inp = play(os.path.join(DAY_DIR, "input.txt"))
assert inp["answer"] == 2098048, inp["answer"]
print("input", inp["answer"], len(inp["rooms"]), "rooms", len(inp["items"]), "items", len(inp["trials"]), "trials")
write({"input": inp})
