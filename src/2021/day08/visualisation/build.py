"""Build seven-segment.html: run ../day08.py on the one-line example (test2.txt), the larger example (test.txt) and the real
input, and inject each entry's patterns and output with the wiring day08.py found for it (from
all_perms, the 5,040 wirings keyed by the ten patterns they produce), plus its two printed answers.
The page decodes the outputs again with that wiring and checks both answers.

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
SCRIPT = os.path.join(DAY_DIR, "day08.py")


def solve(input_path):
    """Run day08.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "seven-segment.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import re


def dataset(name, path, want=None):
    ns, printed = solve(path)
    got = [int(re.search(r"(\d+)$", l).group(1)) for l in printed["lines"] if l.startswith("Part")]
    if want:
        assert got == want, (name, got)
    entries = []
    for p in ns["parts"]:
        wiring = ns["all_perms"]["|".join(p[0])]  # scrambled wire -> real segment
        entries.append({"patterns": p[0], "output": p[1], "wiring": wiring})
    print(name, got, len(entries), "entries")
    return {"name": name, "entries": entries, "answers": got}


one = dataset("one", os.path.join(DAY_DIR, "test2.txt"), [0, 5353])
ex = dataset("example", os.path.join(DAY_DIR, "test.txt"), [26, 61229])
inp = dataset("input", os.path.join(DAY_DIR, "input.txt"))
recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day08.txt"), encoding="utf-8").read())]
assert inp["answers"] == recorded, (inp["answers"], recorded)
write({"one": one, "example": ex, "input": inp})
