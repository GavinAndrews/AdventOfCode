"""Build go-with-the-flow.html: the Elfcode program, how often each line runs, and the divisor sum it is slowly computing.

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
SCRIPT = os.path.join(DAY_DIR, "day19.py")


def solve(input_path):
    """Run day19.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "go-with-the-flow.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day19.py's load_program() and run_program(). For the example it records every step;
# for the input it runs part 1 to the end with a per-line counter, finds the number each part's
# program sums the divisors of (sum_of_divisors_target), and checks part 1's divisor sum
# against the full run.
fns = runpy.run_path(SCRIPT)
load, run = fns["load_program"], fns["run_program"]


def counted(ip_register, program, registers, record=False):
    """run_program() with each instruction wrapped to count how often its line runs."""
    counts = [0] * len(program)
    steps = []
    wrapped = []
    for i, (f, a, b, c) in enumerate(program):
        def g(r, a, b, f=f, i=i):
            counts[i] += 1
            if record:
                steps.append([i] + list(r))
            return f(r, a, b)
        wrapped.append((g, a, b, c))
    out = run(ip_register, wrapped, registers)
    return out, counts, steps


def lines(name):
    return [l.strip() for l in open(os.path.join(DAY_DIR, name)) if l.strip()]


def divisors(n):
    small = [d for d in range(1, int(n ** 0.5) + 1) if n % d == 0]
    return sorted(set(small + [n // d for d in small]))


ex = lines("test.txt")
ipr, prog = load(ex)
out, counts, steps = counted(ipr, prog, [0] * 6, record=True)
assert out[0] == 6
example = {"lines": ex, "ip": ipr, "counts": counts, "steps": steps, "final": out, "answers": [out[0], None]}

src = lines("input.txt")
ipr, prog = load(src)
out, counts, _ = counted(ipr, prog, [0] * 6)
n1, n2 = (fns["sum_of_divisors_target"](ipr, prog, r0) for r0 in (0, 1))
d1, d2 = divisors(n1), divisors(n2)
assert sum(d1) == out[0] == 1374 and sum(d2) == 15826974, (sum(d1), out[0], sum(d2))
inp = {"lines": src, "ip": ipr, "counts": counts, "final": out, "n": [n1, n2], "divisors": [d1, d2],
       "answers": [out[0], sum(d2)]}
print(n1, d1, n2, d2, sum(counts), "instructions")
write({"example": example, "input": inp})
