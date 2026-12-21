"""Build beverage-bandits.html: the cave battle round by round, every elf and goblin with its hit points, at the normal attack power
and at the lowest one that saves every elf.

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
SCRIPT = os.path.join(DAY_DIR, "day15.py")


def solve(input_path):
    """Run day15.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "beverage-bandits.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Subclasses day15.py's Model to snapshot every unit after each round, then replays part 1 and
# the part 2 search (each elf attack power tried, and the round an elf first died).
from itertools import count

fns = runpy.run_path(SCRIPT)
Model = fns["Model"]


class Recorded(Model):
    def __init__(self, lines, elf_attack=None):
        super().__init__(lines, elf_attack)
        self.frames = [self.snap()]

    def snap(self):
        return [[u.team, u.position[0], u.position[1], max(u.hp, 0)] for u in sorted(self.units, key=lambda u: u.position) if u.hp > 0]

    def step(self):
        ok = super().step()
        self.frames.append(self.snap())  # the last frame is the unfinished round where combat ends
        return ok


def dataset(name):
    lines = list(open(os.path.join(DAY_DIR, name)))
    walls = ["".join("#" if c == "#" else "." for c in l.rstrip("\n")) for l in lines if l.strip()]
    m = Recorded(lines)
    rounds, hp = m.run()
    p1 = rounds * hp
    assert p1 == fns["part1"](lines)
    tries = []
    for attack in count(4):
        m2 = Recorded(lines, attack)
        try:
            r2, hp2 = m2.run()
        except Exception:
            tries.append([attack, len(m2.frames) - 1])
            continue
        tries.append([attack, None])
        break
    p2 = r2 * hp2
    assert (p2, attack) == fns["part2"](lines)
    return {"walls": walls, "frames": m.frames, "rounds": rounds, "frames2": m2.frames, "rounds2": r2,
            "attack": attack, "tries": tries, "answers": [p1, p2]}


names = ["test.txt"] + [f"test{i}.txt" for i in range(2, 7)]
data = {("example" if i == 0 else f"example{i + 1}"): dataset(n) for i, n in enumerate(names)}
data["input"] = dataset("input.txt")
assert data["example"]["answers"] == [27730, 4988] and data["input"]["answers"] == [182376, 57540]
print({k: (v["answers"], v["rounds"], v["attack"], v["rounds2"]) for k, v in data.items()})
write(data)
