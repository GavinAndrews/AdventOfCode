"""Build slam-shuffle.html: the shuffle as one linear map p -> a*p + b, built technique by technique, and part 2's repeated
squaring.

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
SCRIPT = os.path.join(DAY_DIR, "day22.py")


def solve(input_path):
    """Run day22.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "slam-shuffle.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


fns = runpy.run_path(SCRIPT)


def dataset(name, n, expect=None):
    lines = fns["read"](os.path.join(DAY_DIR, name))
    d = {"lines": lines, "n": n}
    if expect is not None:
        assert fns["deck_after"](lines, n) == expect, name
        d["deck"] = expect
    return d


data = {
    "example": dataset("test.txt", 10, [0, 3, 6, 9, 2, 5, 8, 1, 4, 7]),
    "example2": dataset("test2.txt", 10, [3, 0, 7, 4, 1, 8, 5, 2, 9, 6]),
    "example3": dataset("test3.txt", 10, [6, 3, 0, 7, 4, 1, 8, 5, 2, 9]),
    "example4": dataset("test4.txt", 10, [9, 2, 5, 8, 1, 4, 7, 0, 3, 6]),
}
inp = dataset("input.txt", 10007)
a, b = fns["shuffle_map"](inp["lines"], 10007)
n, times = 119315717514047, 101741582076661
A, B = fns["repeat"](fns["shuffle_map"](inp["lines"], n), times, n)
inp["answers"] = [(a * 2019 + b) % 10007, (2020 - B) * pow(A, -1, n) % n]  # as day22.py's main
assert inp["answers"] == [6289, 58348342289943], inp["answers"]
data["input"] = inp
print("input", inp["answers"])
write(data)
