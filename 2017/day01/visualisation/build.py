"""Build inverse-captcha.html: the digits round the circle, and which of them match the digit after them, or the one halfway round.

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
    printed = dict(line.split(": ", 1) for line in lines if line.startswith("Part") and ": " in line)
    printed["lines"] = lines
    return ns, printed


def write(data):
    with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
        html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
    out = os.path.join(HERE, "inverse-captcha.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day1.kt), and there is no Kotlin compiler here, so this build repeats it in
# Python: add up every digit that equals the digit after it (part 1) or the digit halfway round the
# circular list (part 2). The examples and answers are Day1Test.kt's.
EX1 = [("1122", 3), ("1111", 4), ("1234", 0), ("91212129", 9)]
EX2 = [("1212", 6), ("1221", 0), ("123425", 4), ("123123", 12), ("12131415", 4)]


def matches(s, offset):
    return [i for i, c in enumerate(s) if c == s[(i + offset) % len(s)]]


def dataset(s, label):
    m1, m2 = matches(s, 1), matches(s, len(s) // 2) if len(s) % 2 == 0 else None
    return {"label": label, "digits": s, "m1": m1, "m2": m2,
            "answers": [sum(int(s[i]) for i in m1), sum(int(s[i]) for i in m2) if m2 is not None else None]}


data = {}
for k, (s, want) in enumerate(EX1):
    data["example" if k == 0 else f"example{k + 1}"] = d = dataset(s, s)
    assert d["answers"][0] == want
for k, (s, want) in enumerate(EX2):
    data[f"example{k + 5}"] = d = dataset(s, s)
    assert d["answers"][1] == want
data["input"] = dataset(open(os.path.join(DAY_DIR, "input.txt")).read().strip(), "Your input")
assert data["input"]["answers"] == [1343, 1274]
write(data)
