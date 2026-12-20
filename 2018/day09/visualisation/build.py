"""Build marble-mania.html: the marble circle turn by turn, and every player's score as the 23s come up.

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
SCRIPT = os.path.join(DAY_DIR, "day09.py")


def solve(input_path):
    """Run day09.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "marble-mania.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Repeats day09.py's deque moves to record each scoring turn (marble, the marble taken, player)
# and, for the small 9-player example, the whole circle each turn; checks against high_score().
from collections import deque

fns = runpy.run_path(SCRIPT)


def play(players, last, circles=False, samples=0):
    circle, scores = deque([0]), [0] * players
    events, states, best = [], [], []
    every = max(1, last // samples) if samples else 0
    for marble in range(1, last + 1):
        if marble % 23:
            circle.rotate(-1)
            circle.append(marble)
        else:
            circle.rotate(7)
            taken = circle.pop()
            scores[marble % players] += marble + taken
            circle.rotate(-1)
            if not samples:
                events.append([marble, taken, marble % players])
        if circles:
            # the current marble is at the right end; show the circle starting from marble 0
            c = list(circle)
            states.append([c, len(c) - 1])
        if every and marble % every == 0:
            best.append([marble, max(scores)])
    return scores, events, states, best


def dataset(name, part2=False):
    players, last = fns["read_game"](os.path.join(DAY_DIR, name))
    scores, events, states, _ = play(players, last, circles=last <= 30)
    assert max(scores) == fns["high_score"](players, last)
    out = {"players": players, "last": last, "events": events, "answers": [max(scores), None]}
    if states:
        out["circles"] = states
    if part2:
        s2, _, _, best = play(players, last * 100, samples=400)
        out["answers"][1] = max(s2)
        out["best2"] = best
        out["winner2"] = s2.index(max(s2))
        assert max(s2) == fns["high_score"](players, last * 100)
    return out


names = ["test.txt"] + [f"test{i}.txt" for i in range(2, 7)]
data = {("example" if i == 0 else f"example{i + 1}"): dataset(n) for i, n in enumerate(names)}
data["input"] = dataset("input.txt", part2=True)
assert [data[k]["answers"][0] for k in list(data)[:6]] == [32, 8317, 146373, 2764, 54718, 37305]
assert data["input"]["answers"] == [439341, 3566801385]
print({k: (v["answers"], len(v["events"])) for k, v in data.items()})
write(data)
