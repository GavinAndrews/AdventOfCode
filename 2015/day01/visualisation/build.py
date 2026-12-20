"""Build not-quite-lisp.html: Santa's floor after every bracket, where he ends up, and the first step into the basement.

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
    out = os.path.join(HERE, "not-quite-lisp.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day1.kt); this repeats its walk in Python and checks the Kotlin tests' values.


def walk(text):
    floors, floor, basement = [0], 0, None
    for i, c in enumerate(text):
        floor += 1 if c == "(" else -1 if c == ")" else 0
        floors.append(floor)
        if floor == -1 and basement is None:
            basement = i + 1
    return floors, basement


for text, want in [("(())", 0), ("()()", 0), ("(((", 3), ("(()(()(", 3), ("))(((((", 3), ("())", -1), ("))(", -1), (")))", -3), (")())())", -3)]:
    assert walk(text)[0][-1] == want  # Day1Test.testExamples
assert walk(")")[1] == 1 and walk("()())")[1] == 5

text = open(os.path.join(DAY_DIR, "input.txt")).read().strip()
floors, basement = walk(text)
assert floors[-1] == 138 and basement == 1771  # Day1Test.testPart1, testPart2
ex_text = "()())(()(("
ex_floors, ex_basement = walk(ex_text)
write({"example": {"text": ex_text, "floors": ex_floors, "basement": ex_basement},
       "input": {"text": text, "floors": floors, "basement": basement}})
