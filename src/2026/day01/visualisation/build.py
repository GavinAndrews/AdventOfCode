"""Build id-tally.html: run ../day01.py on the example and on the real input and inject the list of IDs with the three most
common and three least common as day01.py's Counter ranks them (ties in order of first appearance);
the products are checked against its answers.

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
SCRIPT = os.path.join(DAY_DIR, "day01.py")


def solve(input_path):
    """Run day01.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "id-tally.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


from math import prod


def dataset(name, path):
    ns, printed = solve(path)
    ranked = ns["occ"].most_common()
    most, least = [n for n, _ in ranked[:3]], [n for n, _ in ranked[-3:]]
    assert [str(prod(most)), str(prod(least))] == printed["lines"][-2:]
    print(name, len(ns["numbers"]), "IDs,", len(ranked), "different; most", most, "least", least)
    return {"name": name, "numbers": ns["numbers"], "ranked": ranked, "most": most, "least": least,
            "answers": [prod(most), prod(least)]}


write({"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))})
