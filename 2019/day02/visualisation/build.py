"""Build program-alarm.html: the first Intcode machine stepping through a program, and every noun and verb's output, with the
1202 alarm and the target.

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
SCRIPT = os.path.join(DAY_DIR, "day02.py")


def solve(input_path):
    """Run day02.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "program-alarm.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Wraps day02.py's Add and Multiply classes to record each step (address, the instruction's four
# numbers, the memory it changed); runs the puzzle's five example programs and the gravity
# assist program with noun 12 and verb 2; and runs every noun and verb from 0 to 99, as
# solve() does, to map the output.
fns = runpy.run_path(SCRIPT)
steps = None
for name in ("Add", "Multiply"):
    cls = fns[name]
    real = cls.execute
    def wrapped(self, memory, ip, _real=real):
        if steps is None:  # not tracing
            return _real(self, memory, ip)
        before = list(memory)
        r = _real(self, memory, ip)
        steps.append([ip, before[ip:ip + 4], [[a, before[a], memory[a]] for a in range(len(memory)) if memory[a] != before[a]]])
        return r
    cls.execute = wrapped


def trace(program):
    global steps
    steps = []
    memory = list(program)
    fns["run_program"](memory)
    run = steps + [[steps[-1][0] + 4 if steps else 0, [99], []]]
    return {"program": program, "steps": run, "final": memory}


examples = [[1, 9, 10, 3, 2, 3, 11, 0, 99, 30, 40, 50], [1, 0, 0, 0, 99], [2, 3, 0, 3, 99], [2, 4, 4, 5, 99, 0],
            [1, 1, 1, 4, 99, 5, 6, 0, 99]]
data = {("example" if i == 0 else f"example{i + 1}"): trace(p) for i, p in enumerate(examples)}
assert data["example"]["final"][0] == 3500 and data["example5"]["final"] == [30, 1, 1, 4, 2, 5, 6, 0, 99]

program = [int(x) for x in open(os.path.join(DAY_DIR, "input.txt")).read().split(",")]
alarm = list(program)
alarm[1], alarm[2] = 12, 2
inp = trace(alarm)
steps = None
grid = [[fns["run_program_with_noun_verb"](program, n, v) for v in range(100)] for n in range(100)]
inp["grid"] = grid
inp["answers"] = [fns["part1"](os.path.join(DAY_DIR, "input.txt")), fns["part2"](os.path.join(DAY_DIR, "input.txt"))]
assert inp["answers"] == [3850704, 6718] and inp["final"][0] == inp["answers"][0] == grid[12][2]
assert grid[67][18] == 19690720
data["input"] = inp
print(inp["answers"], len(inp["steps"]), "steps;", "per noun", grid[1][0] - grid[0][0], "per verb", grid[0][1] - grid[0][0])
write(data)
