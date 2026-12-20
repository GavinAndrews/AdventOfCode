"""Build amplification-circuit.html: the five amplifiers in a row and in a feedback loop: every phase order's thruster signal, and the
best order's signals going round.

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
SCRIPT = os.path.join(DAY_DIR, "day07.py")


def solve(input_path):
    """Run day07.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "amplification-circuit.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day07.py's amplifiers() and feedback() for all 120 orders of the phases. For the best
# order it also records the signal leaving each amplifier: once each for part 1, and round after
# round for part 2's loop (each Machine pauses for its next input).
import itertools

fns = runpy.run_path(SCRIPT)
Machine = fns["Machine"]


def chain(program, phases):
    out, gain = [], 0
    for p in phases:
        gain = fns["run_program"](list(program), input_values=[p, gain], return_memory=False)
        out.append(gain)
    return [out]


def loop(program, phases):
    machines = [Machine(list(program), return_memory=False) for _ in range(5)]
    for m, p in zip(machines, phases):
        m.run_to_halt_or_io(input_values=[p])
    rounds, value = [], 0
    while True:
        r = []
        for m in machines:
            value = m.run_to_halt_or_io(input_values=[value])
            r.append(value)
        rounds.append(r)
        if machines[-1].is_halted():
            return rounds


def dataset(name, part):
    program = fns["read_program"](os.path.join(DAY_DIR, name))
    run, phases, trace = (fns["amplifiers"], range(5), chain) if part == 1 else (fns["feedback"], range(5, 10), loop)
    perms = list(itertools.permutations(phases))
    signals = [run(program, p) for p in perms]
    best = max(range(len(perms)), key=lambda i: signals[i])
    rounds = trace(program, perms[best])
    assert rounds[-1][-1] == signals[best]
    return {"part": part, "perms": ["".join(map(str, p)) for p in perms], "signals": signals,
            "best": best, "rounds": rounds}


data = {"example": dataset("test.txt", 1), "example2": dataset("test2.txt", 1), "example3": dataset("test3.txt", 1),
        "example4": dataset("test4.txt", 2), "example5": dataset("test5.txt", 2),
        "input": {"p1": dataset("input.txt", 1), "p2": dataset("input.txt", 2)}}
assert data["example4"]["signals"][data["example4"]["best"]] == 139629729
ans = [data["input"][p]["signals"][data["input"][p]["best"]] for p in ("p1", "p2")]
assert ans == [338603, 63103596], ans
print(ans, len(data["input"]["p2"]["rounds"]), "rounds")
write(data)
