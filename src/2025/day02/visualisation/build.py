"""Build repeated-ids.html: run ../day02.py on the example and on the real input; for every range list the invalid IDs
themselves (by generating each block written out 2 or more times, collected in a set) and the
inclusion-exclusion terms day02.py adds up. The set sums are checked against day02.py's answers,
which never list the IDs.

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
SCRIPT = os.path.join(DAY_DIR, "day02.py")


def solve(input_path):
    """Run day02.py on input_path (it reads input.txt from the current directory).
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
    printed = dict(line.split(": ", 1) for line in lines if line.startswith("Part"))
    printed["lines"] = lines
    return ns, printed


def write(data):
    with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
        html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
    out = os.path.join(HERE, "repeated-ids.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def dataset(name, path):
    ns, printed = solve(path)
    out, t1, t2 = [], 0, 0
    for lo, hi in ns["ranges"]:
        ids = {}  # id -> smallest block length
        for length in range(len(str(lo)), len(str(hi)) + 1):
            for p in range(1, length):
                if length % p:
                    continue
                m = (10**length - 1) // (10**p - 1)
                for h in range(max(10 ** (p - 1), -(-lo // m)), min(10**p - 1, hi // m) + 1):
                    ids[h * m] = min(ids.get(h * m, p), p)
        terms = [[L, d, ns["mobius"](d), ns["block_sum"](lo, hi, L, L // d)]
                 for L in range(len(str(lo)), len(str(hi)) + 1) for d in range(2, L + 1) if L % d == 0]
        twice = [i for i in ids if len(str(i)) % 2 == 0 and str(i)[:len(str(i)) // 2] * 2 == str(i)]
        assert -sum(mu * s for _, _, mu, s in terms) == sum(ids)
        t1 += sum(twice)
        t2 += sum(ids)
        out.append({"lo": lo, "hi": hi, "ids": sorted([i, p] for i, p in ids.items()), "terms": terms})
    assert [str(t1), str(t2)] == [printed["Part 1"], printed["Part 2"]]
    print(name, len(out), "ranges,", sum(len(r["ids"]) for r in out), "invalid IDs")
    return {"name": name, "ranges": out, "answers": [t1, t2]}


write({"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))})
