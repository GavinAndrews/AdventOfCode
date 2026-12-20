"""Build springdroid.html: the two springscript programs from day21.py run on the Intcode, and replayed step by step on made-up
hulls where the WALK program falls and the RUN program gets across.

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
SCRIPT = os.path.join(DAY_DIR, "day21.py")


def solve(input_path):
    """Run day21.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "springdroid.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# day21.py's part1() sends one springscript program (RUN) and prints the damage; the WALK
# program for part 1 is in its comments. Both are run here with its Machine and translate().
#
# The page also needs hulls to show the programs at work, and the puzzle's hulls live inside the
# Intcode. So this makes some up: random hulls with holes, kept when the WALK program falls in
# but the RUN program gets across, which is exactly why part 2 needs sensors E to I.
import random

WALK = ["NOT C J", "AND D J", "NOT A T", "OR T J"]
RUN = ["NOT A J", "NOT B T", "OR T J", "NOT C T", "OR T J", "OR A T", "AND B T", "AND C T",
       "AND D T", "NOT T T", "AND T J", "AND E T", "OR H T", "AND T J", "AND D J"]
fns = runpy.run_path(SCRIPT)


def damage(memory, program, mode):
    m = fns["build_machine"](memory.copy())
    inputs = fns["translate"](program + [mode])
    text = ""
    while True:
        m.run_to_halt_or_io(input_values=inputs, suspend_on_io=True)
        for c in m.outputs:
            if c >= 256:
                return c, text
            text += chr(c)
        m.outputs.clear()
        if m.halted or m.is_waiting_input():
            return None, text


def springscript(program, sensors):
    reg = dict(sensors, T=False, J=False)
    for line in program:
        op, x, y = line.split()
        reg[y] = (reg[x] and reg[y]) if op == "AND" else (reg[x] or reg[y]) if op == "OR" else (not reg[x])
    return reg["J"]


def walk(hull, program, reach):
    """Return the droid's positions and whether it got across; it jumps 4 tiles."""
    x, path = 0, [0]
    while x < len(hull) - 1:
        sense = {chr(65 + i): (hull[x + 1 + i] == "#" if x + 1 + i < len(hull) else True) for i in range(reach)}
        x += 4 if springscript(program, sense) else 1
        path.append(x)
        if x < len(hull) and hull[x] != "#":
            return path, False
    return path, True


rng = random.Random(2019)
hulls = []
while len(hulls) < 4:
    h = "####"
    while len(h) < 40:
        h += rng.choice(["#", "#", "#", ".", "..", "..."]) + "#"
    h += "#" * 9
    walked, w_ok = walk(h, WALK, 4)
    ran, r_ok = walk(h, RUN, 9)
    if not w_ok and r_ok and h not in [x["hull"] for x in hulls]:
        hulls.append({"hull": h})

memory = fns["build_memory"](os.path.join(DAY_DIR, "input.txt"))
p1, _ = damage(memory, WALK, "WALK")
p2, _ = damage(memory, RUN, "RUN")
assert [p1, p2] == [19360288, 1143814750], [p1, p2]
print("input", [p1, p2], "hulls", [x["hull"] for x in hulls])
write({"example": {"hulls": hulls, "walk": WALK, "run": RUN}, "input": {"answers": [p1, p2]}})
