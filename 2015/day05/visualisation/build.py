"""Build doesnt-he-have-intern-elves-for-this.html: every string on Santa's list checked against both sets of rules, with the letters that pass or break
each rule.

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
SCRIPT = os.path.join(DAY_DIR, "day05.py")


def solve(input_path):
    """Run day05.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "doesnt-he-have-intern-elves-for-this.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day5.kt); this repeats its tests in Python, with the same regular expressions, and checks the Kotlin tests' values.
import re


def rules1(s):
    return [sum(s.count(v) for v in "aeiou") >= 3, bool(re.search(r"(.)\1", s)), not any(p in s for p in ("ab", "cd", "pq", "xy"))]


def rules2(s):
    return [bool(re.search(r"(..).*\1", s)), bool(re.search(r"(.).\1", s))]


nice1 = lambda s: all(rules1(s))
nice2 = lambda s: all(rules2(s))
assert [nice1(s) for s in ("ugknbfddgicrmopn", "aaa", "jchzalrnumimnmhp", "haegwjzuvuyypxyu", "dvszwmarrgswjxmb")] == [True, True, False, False, False]
assert [nice2(s) for s in ("qjhvhtzxzqqjkmpb", "xxyxx", "uurcxstgmygtbstg", "ieodomkazucvgmuy")] == [True, True, False, False]


def dataset(strings, label):
    return {"label": label, "strings": strings, "r1": [[int(x) for x in rules1(s)] for s in strings], "r2": [[int(x) for x in rules2(s)] for s in strings],
            "answers": [sum(map(nice1, strings)), sum(map(nice2, strings))]}


strings = [line.strip() for line in open(os.path.join(DAY_DIR, "input.txt")) if line.strip()]
data = {"example": dataset(["ugknbfddgicrmopn", "aaa", "jchzalrnumimnmhp", "haegwjzuvuyypxyu", "dvszwmarrgswjxmb",
                            "qjhvhtzxzqqjkmpb", "xxyxx", "uurcxstgmygtbstg", "ieodomkazucvgmuy"], "Examples"),
        "input": dataset(strings, "Your list")}
assert data["input"]["answers"] == [238, 69]  # Day5Test.testPart1, testPart2
write(data)
