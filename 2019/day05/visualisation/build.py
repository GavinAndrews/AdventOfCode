"""Build sunny-with-asteroids.html: the TEST diagnostic program stepping through day05.py's interpreter: each instruction decoded, its
parameter modes, its reads and writes.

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
    out = os.path.join(HERE, "sunny-with-asteroids.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# day05.py's run_program() makes its instruction objects itself, so this wraps the classes'
# execute() methods to record each step: the address, the instruction's numbers, the memory it
# changed (by comparing before and after) and anything it output.
fns = runpy.run_path(SCRIPT)
CLASSES = ["Add", "Multiply", "StoreInput", "Output", "Equals", "LessThan", "JumpIfTrue", "JumpIfFalse"]
LENGTH = {1: 4, 2: 4, 3: 2, 4: 2, 5: 3, 6: 3, 7: 4, 8: 4, 99: 1}
steps = None
for name in CLASSES:
    cls = fns[name]
    real = cls.execute
    def wrapped(self, machine, memory, modes, input_value, _real=real):
        ip = machine.get_ip()
        before = list(memory)
        _real(self, machine, memory, modes, input_value)
        op = before[ip] % 100
        changed = [[a, before[a], memory[a]] for a in range(len(memory)) if memory[a] != before[a]]
        out = machine.get_last_output() if op == 4 else None
        steps.append([ip, before[ip:ip + LENGTH[op]], changed, out, machine.get_ip()])
    cls.execute = wrapped


def trace(program, value):
    global steps
    steps = []
    result = fns["run_program"](list(program), input_value=value, return_memory=False)
    run = steps
    run.append([run[-1][4] if run else 0, [99], [], None, None])  # the halt
    return {"input": value, "steps": run, "result": result}


def example(program, values):
    return {"program": program, "runs": [trace(program, v) for v in values]}


larger = [3, 21, 1008, 21, 8, 20, 1005, 20, 22, 107, 8, 21, 20, 1006, 20, 31, 1106, 0, 36, 98, 0, 0, 1002, 21, 125,
          20, 4, 20, 1105, 1, 46, 104, 999, 1105, 1, 46, 1101, 1000, 1, 20, 4, 20, 1105, 1, 46, 98, 99]
data = {"example": example([1002, 4, 3, 4, 33], [0]),
        "example2": example([3, 9, 8, 9, 10, 9, 4, 9, 99, -1, 8], [7, 8]),
        "example3": example([3, 3, 1107, -1, 8, 3, 4, 3, 99], [7, 8]),
        "example4": example([3, 12, 6, 12, 15, 1, 13, 14, 13, 4, 13, 99, -1, 0, 1, 9], [0, 5]),
        "example5": example(larger, [7, 8, 9])}
assert [r["result"] for r in data["example5"]["runs"]] == [999, 1000, 1001]
assert [r["result"] for r in data["example2"]["runs"]] == [0, 1]
program = [int(x) for x in open(os.path.join(DAY_DIR, "input.txt")).read().split(",")]
data["input"] = {"program": program, "runs": [trace(program, 1), trace(program, 5)]}
res = [r["result"] for r in data["input"]["runs"]]
assert res == [9654885, 7079459], res
assert res[0] == fns["part"](os.path.join(DAY_DIR, "input.txt"), 1)
print(res, [len(r["steps"]) for r in data["input"]["runs"]], "steps")
write(data)
