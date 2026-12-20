"""Build i-was-told-there-would-be-no-math.html: every present's box, the wrapping paper and ribbon it needs, and the running totals.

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
    printed = dict(line.split(": ", 1) for line in lines if line.startswith("Part") and ": " in line)
    printed["lines"] = lines
    return ns, printed


def write(data):
    with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
        html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
    out = os.path.join(HERE, "i-was-told-there-would-be-no-math.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day2.kt); this repeats its sums in Python and checks the Kotlin tests' values.
import re


def boxes(path):
    return [list(map(int, m)) for m in re.findall(r"(\d+)x(\d+)x(\d+)", open(path).read())]


def paper(l, w, h):
    a, b, _ = sorted((l, w, h))
    return 2 * l * w + 2 * w * h + 2 * h * l + a * b


def ribbon(l, w, h):
    a, b, _ = sorted((l, w, h))
    return 2 * a + 2 * b + l * w * h


def dataset(path, label):
    bs = boxes(path)
    return {"label": label, "boxes": bs, "paper": [paper(*b) for b in bs], "ribbon": [ribbon(*b) for b in bs]}


data = {"example": dataset(os.path.join(DAY_DIR, "test.txt"), "Example"), "input": dataset(os.path.join(DAY_DIR, "input.txt"), "Your presents")}
assert data["example"]["paper"] == [58, 43] and data["example"]["ribbon"] == [34, 14]  # the puzzle's two examples
assert sum(data["example"]["paper"]) == 101 and sum(data["example"]["ribbon"]) == 48  # Day2Test.testExample
assert sum(data["input"]["paper"]) == 1606483 and sum(data["input"]["ribbon"]) == 3842356  # Day2Test.testPart1
write(data)
