"""Build chronal-conversion.html: the activation system's Elfcode, how often each line runs, and the sequence of halting values it
produces until one repeats.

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
    out = os.path.join(HERE, "chronal-conversion.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# day21.py replaces the Elfcode with its reverse-engineered Python loop. This:
#
# 1. runs the Elfcode itself (a small interpreter here) with register 0 set to part 1's answer,
#    to check the program really halts then, and counts how often each line runs;
# 2. generates the values register 0 is compared with (the loop's c each time a <= 255), in
#    order until one repeats, with day21.py's own arithmetic, and checks both answers against
#    run_activation_system().
import contextlib, io

src = open(SCRIPT, encoding="utf-8").read()
src = src[:src.index("magic_number = int(")]
g = {}
exec(compile(src, SCRIPT, "exec"), g)
lines = [l.strip() for l in open(os.path.join(DAY_DIR, "input.txt")) if l.strip()]
ipreg = int(lines[0].split()[1])
prog = [(l.split()[0], *map(int, l.split()[1:])) for l in lines[1:]]
magic = int(lines[8].split()[1])
p1 = g["run_activation_system"](magic, True)
p2 = g["run_activation_system"](magic, False)

OPS = {"addr": lambda r, a, b: r[a] + r[b], "addi": lambda r, a, b: r[a] + b,
       "mulr": lambda r, a, b: r[a] * r[b], "muli": lambda r, a, b: r[a] * b,
       "banr": lambda r, a, b: r[a] & r[b], "bani": lambda r, a, b: r[a] & b,
       "borr": lambda r, a, b: r[a] | r[b], "bori": lambda r, a, b: r[a] | b,
       "setr": lambda r, a, b: r[a], "seti": lambda r, a, b: a,
       "gtir": lambda r, a, b: int(a > r[b]), "gtri": lambda r, a, b: int(r[a] > b), "gtrr": lambda r, a, b: int(r[a] > r[b]),
       "eqir": lambda r, a, b: int(a == r[b]), "eqri": lambda r, a, b: int(r[a] == b), "eqrr": lambda r, a, b: int(r[a] == r[b])}


def run(reg0, limit=10 ** 7):
    r = [reg0, 0, 0, 0, 0, 0]
    counts = [0] * len(prog)
    n = 0
    while 0 <= r[ipreg] < len(prog) and n < limit:
        ip = r[ipreg]
        op, a, b, c = prog[ip]
        counts[ip] += 1
        r[c] = OPS[op](r, a, b)
        r[ipreg] += 1
        n += 1
    return n, counts, n < limit


steps, counts, halted = run(p1)
assert halted, "part 1's value should make the program halt"
# the sequence of values compared with register 0
seq, seen, c = [], set(), 0
while True:
    a = c | 65536
    c = magic
    while True:
        c = (((c + (a & 255)) & 16777215) * 65899) & 16777215
        if a < 256:
            break
        a //= 256
    if c in seen:
        repeat_at = seq.index(c)
        break
    seen.add(c)
    seq.append(c)
assert seq[0] == p1 and seq[-1] == p2, (seq[0], seq[-1], p1, p2)
assert [p1, p2] == [11050031, 11341721]
print(p1, p2, steps, "steps;", len(seq), "values; repeats", seq[len(seq) - 1], "-> back to index", repeat_at)
write({"input": {"lines": lines, "counts": counts, "steps": steps, "seq": seq, "repeat": repeat_at,
                 "eqLine": next(i for i, p in enumerate(prog) if p[0] == "eqrr" and 0 in p[1:3]),
                 "answers": [p1, p2]}})
