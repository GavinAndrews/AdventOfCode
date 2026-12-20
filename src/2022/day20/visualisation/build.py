"""Build mixing.html: run ../day20.py on the example and on the real input; then use its _mix to record the ring order
after every round of both parts, and inject that with the numbers and its two printed answers. The
page mixes round 1 itself move by move and checks the grove coordinates.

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
    out = os.path.join(HERE, "mixing.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def orders(ns, nums, key, rounds):
    tuples = list(enumerate(n * key for n in nums))
    out = [[i for i, _ in tuples]]
    for _ in range(rounds):
        ns["_mix"](tuples)
        out.append([i for i, _ in tuples])
    return out


def dataset(name, path):
    ns, printed = solve(path)
    got = [int(x) for x in printed["lines"][-2:]]
    if name == "example":
        assert got == [3, 1623178306], got
    nums = [int(l) for l in open(path) if l.strip()]
    o1, o2 = orders(ns, nums, 1, 1), orders(ns, nums, 811589153, 10)
    for o, key, ans in ((o1[-1], 1, got[0]), (o2[-1], 811589153, got[1])):
        z = o.index(nums.index(0))
        assert sum(nums[o[(z + k) % len(o)]] * key for k in (1000, 2000, 3000)) == ans
    print(name, len(nums), got)
    return {"name": name, "nums": nums, "orders": [o1, o2], "answers": got}


write({"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))})
