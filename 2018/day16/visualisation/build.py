"""Build chronal-classification.html: the samples, how many opcodes each one fits, the elimination that pins each number to its opcode,
and the test program's run.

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
SCRIPT = os.path.join(DAY_DIR, "day16.py")


def solve(input_path):
    """Run day16.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "chronal-classification.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day16.py's behaves_like() for every sample, find_opcodes() with a list to record each
# elimination round, and part1()/part2(); also runs the test program to record register 0.
fns = runpy.run_path(SCRIPT)
F = fns["functions"]
NAMES = [f.__name__ for f in F]


def samples(lines):
    out = []
    for line in lines:
        if "Before" in line:
            before = fns["parse"](line)
        elif "After" in line:
            after = fns["parse"](line)
            fits = []
            for f in F:
                r = list(before)
                f(r, *ins[1:])
                fits.append(r == after)
            assert sum(fits) == fns["behaves_like"](ins, before, after)
            out.append({"before": before, "ins": ins, "after": after, "fits": fits})
        elif line.strip():
            ins = fns["parse"](line)
    return out


ex = list(open(os.path.join(DAY_DIR, "test.txt")))
example = {"samples": samples(ex), "names": NAMES}
example["answers"] = [fns["part1"](ex), None]
assert example["answers"][0] == 1 and sum(example["samples"][0]["fits"]) == 3

lines = list(open(os.path.join(DAY_DIR, "input.txt")))
rounds = []
opcodes = fns["find_opcodes"](lines, rounds)
start = max(i for i, x in enumerate(lines) if not x.strip()) + 1
r = [0] * 4
trace = []
for line in lines[start:]:
    op, a, b, c = fns["parse"](line)
    opcodes[op](r, a, b, c)
    trace.append(r[0])
inp = {"names": NAMES, "counts": [sum(s["fits"]) for s in samples(lines)],
       "rounds": [[[F.index(f) for f in rd[i]] for i in range(16)] for rd in rounds],
       "mapping": [F.index(opcodes[i]) for i in range(16)], "trace": trace,
       "answers": [fns["part1"](lines), fns["part2"](lines)]}
assert inp["answers"] == [560, 622] and r[0] == 622
print(len(inp["counts"]), "samples;", len(rounds), "rounds;", len(trace), "program lines")
write({"example": example, "input": inp})
