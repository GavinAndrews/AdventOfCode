"""Build reactor.html: run ../day22.py on the part 2 example and on the real input, and inject
into template.html the reboot steps and, after each step, what day22.py's signed-cuboid tally
looks like: how many cuboids it holds (added and subtracted), how many corrections the step
made, and how many cubes are on (in the whole reactor and in the -50..50 region).

The trace re-runs cubes_on()'s loop with day22.py's own overlap() and volume(), and checks the
final counts against day22.py's two answers. The page draws a slice through the reactor by
painting each step's rectangle in order, which is exactly the on/off state at that slice.

Run from anywhere:  python build.py
"""
import contextlib
import io
import json
import os
import runpy
import shutil
import tempfile
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
SCRIPT = os.path.join(DAY_DIR, "day22.py")


def solve(input_path):
    """Run day22.py on input_path (it reads input.txt from the current directory)."""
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


def trace(ns, steps):
    """cubes_on()'s loop, recording the tally after each step."""
    overlap, volume = ns["overlap"], ns["volume"]
    tally, total, out = Counter(), 0, []
    for on, cuboid in steps:
        corrections = Counter()
        for k, sign in tally.items():
            shared = overlap(cuboid, k)
            if shared:
                corrections[shared] -= sign
        if on:
            corrections[cuboid] += 1
        tally.update(corrections)
        tally = Counter({k: s for k, s in tally.items() if s})
        total += sum(s * volume(k) for k, s in corrections.items())
        out.append({"corrections": sum(1 for s in corrections.values() if s), "plus": sum(1 for s in tally.values() if s > 0),
                    "minus": sum(1 for s in tally.values() if s < 0), "on": total})
    assert total == sum(s * volume(k) for k, s in tally.items())
    return out


def dataset(name, input_path):
    ns, answers = solve(input_path)
    steps = ns["steps"]
    full = trace(ns, steps)
    assert full[-1]["on"] == answers[1]
    region = ns["REGION"]
    # the -50..50 count after each step: trace the clipped steps, keeping each step's place
    clipped = [(on, ns["overlap"](c, region)) for on, c in steps]
    inner = trace(ns, [(on, c) for on, c in clipped if c])
    it = iter(inner)
    last = 0
    for f, (_, c) in zip(full, clipped):
        if c:
            last = next(it)["on"]
        f["region"] = last
    assert full[-1]["region"] == answers[0]
    for f in full:
        assert f["on"] < 2 ** 53
    big = max(f["plus"] + f["minus"] for f in full)
    print(f"{name}: {len(steps)} steps, largest tally {big} cuboids, final tally "
          f"{full[-1]['plus']} + / {full[-1]['minus']} -; on {answers[1]}, in region {answers[0]}")
    return {"name": name, "steps": [[int(on), *c] for on, c in steps], "trace": full, "answers": answers}


data = {"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
        "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))}

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "reactor.html")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("wrote", out, f"({os.path.getsize(out):,} bytes)")
