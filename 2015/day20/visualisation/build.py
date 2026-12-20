"""Build infinite-elves-and-infinite-houses.html: the presents at every house up to the answer, the record-breaking houses, and why the answer has so
many divisors.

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
SCRIPT = os.path.join(DAY_DIR, "day20.py")


def solve(input_path):
    """Run day20.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "infinite-elves-and-infinite-houses.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import numpy as np

sol = runpy.run_path(SCRIPT)
presents_upto, read_target = sol["presents_upto"], sol["read_target"]


def factor(n):
    out, p = [], 2
    while p * p <= n:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    return out + ([n] if n > 1 else [])


def dataset(target, per_elf, limit, label, buckets=900):
    p = presents_upto(target // per_elf + 1, per_elf, limit)
    house = int(np.argmax(p >= target))
    span = p[1:house + 1]
    edges = np.linspace(0, len(span), buckets + 1).astype(int)
    peaks = [int(span[a:b].max()) for a, b in zip(edges, edges[1:])]
    best, records = 0, []
    for h in range(1, house + 1):
        if p[h] > best:
            best = int(p[h])
            records.append([h, best])
    return {"label": label, "target": target, "per": per_elf, "limit": limit, "house": house, "presents": int(p[house]),
            "peaks": peaks, "records": records, "factors": factor(house)}


target = read_target(os.path.join(DAY_DIR, "input.txt"))
ex = presents_upto(9, 10)[1:].tolist()
data = {"example": {"houses": ex}, "input": dataset(target, 10, None, "Part 1"), "input2": dataset(target, 11, 50, "Part 2: 50 houses each, 11 presents")}
assert ex == [10, 30, 40, 70, 60, 120, 80, 150, 130]
assert data["input"]["house"] == 776160 and data["input2"]["house"] == 786240
write(data)
