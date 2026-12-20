"""Build a-maze-of-twisty-trampolines-all-alike.html: the jump offsets as the program bounces through them, and how many steps it takes to escape.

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
SCRIPT = os.path.join(DAY_DIR, "day05.py")


def solve(input_path):
    """Run day05.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "a-maze-of-twisty-trampolines-all-alike.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day5.kt), and there is no Kotlin compiler here, so this build repeats its
# loop in Python: jump by the offset under the pointer, then change that offset (part 1: +1; part 2:
# -1 if it was 3 or more, else +1); count the jumps until the pointer leaves the list. The answers
# are checked against Day5Test.kt's expected values.


def run(offsets, part2, frames=0):
    mem, pc, steps = offsets[:], 0, 0
    total = None
    snaps, every = [], None
    if frames:
        total = run(offsets, part2)[0]
        every = max(1, total // frames)
    visits = [0] * len(mem)
    while 0 <= pc < len(mem):
        if every and steps % every == 0:
            snaps.append({"step": steps, "pc": pc, "mem": mem[:]})
        cur = mem[pc]
        visits[pc] += 1
        mem[pc] += -1 if part2 and cur >= 3 else 1
        pc += cur
        steps += 1
    if frames:
        snaps.append({"step": steps, "pc": pc, "mem": mem[:]})
    return steps, snaps, visits


def dataset(name):
    offs = [int(x) for x in open(os.path.join(DAY_DIR, name)).read().split()]
    small = len(offs) < 20
    out = {"offsets": offs, "answers": []}
    for part2 in (False, True):
        n, snaps, visits = run(offs, part2, frames=10 ** 6 if small else 40)
        out["answers"].append(n)
        out["p2" if part2 else "p1"] = {"snaps": snaps, "visits": visits}
    return out


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"] == [5, 10] and data["input"]["answers"] == [358309, 28178177]
write(data)
