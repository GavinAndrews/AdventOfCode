"""Build sensor-boost.html: the Intcode computer running: which addresses it executes, reads and writes, the instruction mix,
and the relative base over time.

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
    out = os.path.join(HERE, "sensor-boost.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Runs day09.py's Machine and watches it: each instruction object's execute() is wrapped to log
# the address, opcode and relative base, and safe_read()/safe_write() to count memory traffic.
# The examples are the puzzle's three test programs (also in day09Test.py); the input is the
# BOOST program in test mode (input 1) and sensor boost mode (input 2).
fns = runpy.run_path(SCRIPT)
Machine = fns["Machine"]
NAMES = {1: "add", 2: "mul", 3: "in", 4: "out", 5: "jump-if-true", 6: "jump-if-false", 7: "less-than",
         8: "equals", 9: "relative-base", 99: "halt"}


def trace(program, inputs, keep=4000):
    m = Machine(memory=list(program), return_memory=False)
    size0 = len(program)
    steps, execs, reads, writes, ops = [], {}, {}, {}, {}
    real_read, real_write = m.safe_read, m.safe_write
    def rd(loc):
        reads[loc] = reads.get(loc, 0) + 1
        return real_read(loc)
    def wr(loc, v):
        writes[loc] = writes.get(loc, 0) + 1
        return real_write(loc, v)
    m.safe_read, m.safe_write = rd, wr
    for code, ins in list(m.opCodes.items()):
        def wrapped(machine, modes, input_values, _ins=ins, _code=code, _real=ins.execute):
            ip = machine.get_ip()
            execs[ip] = execs.get(ip, 0) + 1
            ops[_code] = ops.get(_code, 0) + 1
            steps.append([ip, _code, machine.relative_base])
            return _real(machine, modes, input_values)
        ins.execute = wrapped
    m.run_to_halt_or_io(input_values=list(inputs), suspend_on_io=False)
    n = len(steps)
    stride = max(1, n // keep)
    # reads include the instruction fetches as well as the data reads
    return {"size": size0, "mem": len(m.memory), "steps": n, "stride": stride,
            "trace": steps[::stride], "execs": sorted(execs.items()), "writes": sorted(writes.items()),
            "reads": sorted(reads.items()), "ops": {NAMES[k]: v for k, v in sorted(ops.items())},
            "outputs": m.outputs if len(m.outputs) < 40 else m.outputs[-5:]}


examples = [[109, 1, 204, -1, 1001, 100, 1, 100, 1008, 100, 16, 101, 1006, 101, 0, 99],
            [1102, 34915192, 34915192, 7, 4, 7, 99, 0],
            [104, 1125899906842624, 99]]
data = {}
for i, p in enumerate(examples):
    t = trace(p, [])
    t["program"] = p
    data["example" if i == 0 else f"example{i + 1}"] = t
assert data["example"]["outputs"] == examples[0]  # the quine prints itself
assert data["example2"]["outputs"] == [1219070632396864]
program = fns["read_program"](os.path.join(DAY_DIR, "input.txt"))
# both BOOST runs go under the one "input" key: the trace says which opcodes sit at which
# addresses, which is part of the program, and the site leaves out everything under "input"
data["input"] = {"test": trace(program, [1]), "boost": trace(program, [2])}
assert data["input"]["test"]["outputs"][-1] == 3601950151 and data["input"]["boost"]["outputs"][-1] == 64236
assert data["input"]["test"]["outputs"][-1] == fns["boost"](os.path.join(DAY_DIR, "input.txt"), 1)
print({k: v.get("steps") for k, v in data.items()}, data["input"]["boost"]["steps"])
write(data)
