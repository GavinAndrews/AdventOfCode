"""Build repose-record.html: every guard's sleep by minute past midnight, the nights it comes from, and the two strategies'
picks.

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
SCRIPT = os.path.join(DAY_DIR, "day04.py")


def solve(input_path):
    """Run day04.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "repose-record.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day04.py's read_records(), sleep_minutes(), part1() and part2(); also splits the sorted
# records into nights (guard and asleep spans) for the timeline.
import re

fns = runpy.run_path(SCRIPT)


def dataset(name):
    recs = fns["read_records"](os.path.join(DAY_DIR, name))
    asleep = fns["sleep_minutes"](recs)
    nights = []
    for r in recs:
        mm = int(r[15:17])
        if m := re.search(r"#(\d+)", r):
            nights.append([r[6:11], int(m[1]), []])
        elif "falls asleep" in r:
            start = mm
        else:
            nights[-1][2].append([start, mm])
    guards = sorted(asleep)
    p1, p2 = fns["part1"](asleep), fns["part2"](asleep)
    return {"guards": guards, "counts": [[asleep[g][m] for m in range(60)] for g in guards], "nights": nights, "answers": [p1, p2]}


data = {"example": dataset("test.txt"), "input": dataset("input.txt")}
assert data["example"]["answers"] == [240, 4455] and data["input"]["answers"] == [35623, 23037]
print({k: (v["answers"], len(v["guards"]), len(v["nights"])) for k, v in data.items()})
write(data)
