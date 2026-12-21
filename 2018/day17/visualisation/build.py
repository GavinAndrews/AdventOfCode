"""Build reservoir-research.html: the clay veins, and the water spreading down from the spring: flowing sand and water at rest, in the
order the solution reaches them.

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
    out = os.path.join(HERE, "reservoir-research.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Runs day17.py's Model with its two water sets swapped for sets that remember the order cells
# first join them. Exports the final picture as run-length encoded rows ('.' sand, '#' clay,
# '|' flowing, '~' still), and, for every wet cell in reading order, the stage (0-93, one
# printable character each) at which it first got wet and, for still water, came to rest.
fns = runpy.run_path(SCRIPT)
STAGES = 94


class Ordered(set):
    def __init__(self, log, kind):
        super().__init__()
        self.log, self.kind = log, kind

    def add(self, cell):
        if cell not in self:
            self.log.append((cell, self.kind))
        super().add(cell)


def rle(row):
    out, i = [], 0
    while i < len(row):
        j = i
        while j < len(row) and row[j] == row[i]:
            j += 1
        out.append(row[i] + (str(j - i) if j - i > 1 else ""))
        i = j
    return "".join(out)


def dataset(name):
    m = fns["Model"](open(os.path.join(DAY_DIR, name)))
    log = []
    m.flowing, m.still = Ordered(log, "|"), Ordered(log, "~")
    calls = [0]
    for f in ("fall", "scan"):
        orig = getattr(m, f)
        def wrapped(*a, orig=orig):
            calls[0] += 1
            return orig(*a)
        setattr(m, f, wrapped)
    m.run(500, 0)
    answers = [m.count_all(), m.count_still()]
    x0, x1, y0, y1 = m.x0 - 1, m.x1 + 1, m.y0, m.y1
    # keep only what is in bounds, as the answers count it
    log = [(c, k) for c, k in log if y0 <= c[1] <= y1]
    first, rest = {}, {}
    for i, (c, k) in enumerate(log):
        stage = i * STAGES // len(log)
        first.setdefault(c, stage)
        if k == "~":
            rest[c] = stage
    rows = []
    for y in range(y0, y1 + 1):
        rows.append(rle("".join("#" if (x, y) in m.clay else "~" if (x, y) in m.still else "|" if (x, y) in m.flowing else "." for x in range(x0, x1 + 1))))
    wet = [(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) if (x, y) in m.still or (x, y) in m.flowing]
    ch = lambda s: chr(33 + s)
    return {"x0": x0, "y0": y0, "w": x1 - x0 + 1, "h": y1 - y0 + 1, "spring": 500 - x0, "rows": rows,
            "first": "".join(ch(first[c]) for c in wet), "rest": "".join(ch(rest[c]) for c in wet if c in m.still),
            "calls": calls[0], "answers": answers}


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"] == [57, 29] and data["input"]["answers"] == [34775, 27086], data["input"]["answers"]
print({k: (v["answers"], v["w"], v["h"], v["calls"]) for k, v in data.items()})
write(data)
