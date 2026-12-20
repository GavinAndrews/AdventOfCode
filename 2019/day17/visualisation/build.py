"""Build set-and-forget.html: the scaffold from the camera, its intersections, and the robot's path split into the three movement
routines.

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
    out = os.path.join(HERE, "set-and-forget.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# day17.py's part1() draws the camera view in a window and prints everything; this does the
# same steps with its Machine and returns them:
#
# 1. The camera: run the program and read its ASCII output into a grid.
# 2. Part 1: an intersection is a scaffold tile with scaffold on all four sides; the answer
#    is the sum of x * y over them.
# 3. The path: from the robot, go straight while there is scaffold, else turn right, else
#    left, else stop (as day17.py's walk), giving moves like R10, L4.
# 4. Part 2: the path must be given as a main routine of A, B and C and the three routines,
#    each at most 20 characters. day17.py's were worked out by hand from the printed path;
#    for the examples, compress() below finds a split by trying every length for A, then B,
#    then C, each starting where the path is not yet covered. Then run the program again
#    with memory[0] = 2 and the routines: its last output is the dust collected.
fns = runpy.run_path(SCRIPT)
HAND = ["A,B,A,C,A,B,C,B,C,B", "R,10,R,10,R,6,R,4", "R,10,R,10,L,4", "R,4,L,4,L,10,L,10"]
STEP = {"^": (0, -1), ">": (1, 0), "v": (0, 1), "<": (-1, 0)}
RIGHT = {(0, -1): (1, 0), (1, 0): (0, 1), (0, 1): (-1, 0), (-1, 0): (0, -1)}


def camera(memory):
    m = fns["build_machine"](memory.copy())
    text = ""
    while True:
        m.run_to_halt_or_io(input_values=[], suspend_on_io=True)
        text += "".join(chr(c) for c in m.outputs)
        m.outputs.clear()
        if m.halted or m.is_waiting_input():
            return [l for l in text.split("\n") if l]


def analyse(grid):
    sc = lambda x, y: 0 <= y < len(grid) and 0 <= x < len(grid[y]) and grid[y][x] in "#^v<>"
    cross = [[x, y] for y in range(len(grid)) for x in range(len(grid[y]))
             if sc(x, y) and all(sc(x + dx, y + dy) for dx, dy in STEP.values())]
    (x, y), d = next(((x, y), STEP[c]) for y, r in enumerate(grid) for x, c in enumerate(r) if c in STEP)
    moves, tiles = [], [[x, y]]
    while True:
        r = RIGHT[d]
        l = (-r[0], -r[1])
        if not moves and sc(x + d[0], y + d[1]):  # facing along the scaffold already
            turn = ""
        elif sc(x + r[0], y + r[1]):
            turn, d = "R", r
        elif sc(x + l[0], y + l[1]):
            turn, d = "L", l
        else:
            break
        n = 0
        while sc(x + d[0], y + d[1]):
            x, y, n = x + d[0], y + d[1], n + 1
            tiles.append([x, y])
        moves.append(turn + str(n))
    return {"grid": grid, "cross": cross, "moves": moves, "tiles": tiles,
            "alignment": sum(x * y for x, y in cross)}


def as_text(moves):
    return ",".join(m[0] + "," + m[1:] for m in moves)


def compress(moves):
    def go(rest, funcs, main):
        if len(",".join(main)) > 20:  # the main routine has the same 20-character limit
            return None
        if not rest:
            return main, funcs
        for name, f in zip("ABC", funcs):
            if rest[:len(f)] == f:
                found = go(rest[len(f):], funcs, main + [name])
                if found:
                    return found
        if len(funcs) < 3:
            for n in range(1, len(rest) + 1):
                f = rest[:n]
                if len(as_text(f)) > 20:
                    break
                found = go(rest[n:], funcs + [f], main + ["ABC"[len(funcs)]])
                if found:
                    return found
        return None
    main, funcs = go(moves, [], [])
    return [",".join(main)] + [as_text(f) for f in funcs]


def expand(routines):
    main, *funcs = routines
    return ",".join(funcs["ABC".index(c)] for c in main.split(","))


def dust(memory, routines):
    mem = memory.copy()
    mem[0] = 2
    m = fns["build_machine"](mem)
    inputs = [ord(c) for c in "\n".join(routines + ["n"]) + "\n"]
    last = None
    while True:
        m.run_to_halt_or_io(input_values=inputs, suspend_on_io=True)
        if m.outputs:
            last = m.outputs[-1]
        m.outputs.clear()
        if m.halted or m.is_waiting_input():
            return last


def example(name):
    d = analyse([l.rstrip("\n") for l in open(os.path.join(DAY_DIR, name)) if l.strip()])
    if d["moves"][0][0] in "RL":  # a path that starts straight on cannot be put into routines
        d["routines"] = compress(d["moves"])
        assert expand(d["routines"]) == as_text(d["moves"])
    return d


ex = example("test.txt")
assert ex["alignment"] == 76, ex["alignment"]
ex2 = example("test2.txt")
assert as_text(ex2["moves"]) == "R,8,R,8,R,4,R,4,R,8,L,6,L,2,R,4,R,4,R,8,R,8,R,8,L,6,L,2"  # the puzzle's path
memory = fns["build_memory"](os.path.join(DAY_DIR, "input.txt"))
inp = analyse(camera(memory))
assert expand(HAND) == as_text(inp["moves"]), "the hand-made routines cover the path"
assert all(len(r) <= 20 for r in HAND) and all(len(r) <= 20 for r in ex2["routines"])
inp["routines"] = HAND
inp["answers"] = [inp["alignment"], dust(memory, HAND)]
assert inp["answers"] == [4112, 578918], inp["answers"]
print("example", ex["alignment"], "example2", ex2["routines"], "input", inp["answers"])
write({"example": ex, "example2": ex2, "input": inp})
