"""Build monster-messages.html: run ../day19.py on the puzzle's second example (test2.txt, the one with rules 8 and 11) and on the
real input, and inject the messages with its two printed answers, the lengths of the regular
expressions it builds, and the strings rules 42 and 31 can match (both finite, all one length). In
these rule sets 0 is 8 11, 8 is 42 and 11 is 42 31, so a message is valid in part 1 when it is
exactly 42 42 31, and in part 2 (8: 42 | 42 8, 11: 42 31 | 42 11 31) when it is m chunks matching 42
then n matching 31 with m > n >= 1. The page splits every message into chunks itself and checks both
counts.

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
SCRIPT = os.path.join(DAY_DIR, "day19.py")


def solve(input_path):
    """Run day19.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "monster-messages.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


import itertools


def language(rules, r):
    """Every string rule r matches (finite when there are no loops)."""
    body = rules[r]
    if body.startswith('"'):
        return {body[1]}
    out = set()
    for alt in body.split(" | "):
        for parts in itertools.product(*(language(rules, t) for t in alt.split())):
            out.add("".join(parts))
    return out


def dataset(name):
    ns, printed = solve(os.path.join(DAY_DIR, name))
    p1, p2 = map(int, printed["lines"][:2])
    text = open(os.path.join(DAY_DIR, name)).read()
    rs, ms = text.strip().split("\n\n")
    rules = dict(line.split(": ") for line in rs.split("\n"))
    assert (rules["0"], rules["8"], rules["11"]) == ("8 11", "42", "42 31")  # the structure the page relies on
    l42, l31 = sorted(language(rules, "42")), sorted(language(rules, "31"))
    assert len({len(s) for s in l42 + l31}) == 1 and not set(l42) & set(l31)
    return {"messages": ms.split(), "l42": l42, "l31": l31, "answers": [p1, p2], "rules": len(rules),
            "regex": [len(ns["rules_re"].pattern), len(ns["r"].pattern)]}


ex = dataset("test2.txt")
assert ex["answers"] == [3, 12], ex["answers"]
inp = dataset("input.txt")
assert inp["answers"] == [291, 409], inp["answers"]
print("example", ex["answers"], ex["regex"], "input", inp["answers"], inp["regex"], len(inp["l42"]), "strings of length", len(inp["l42"][0]))
write({"example": ex, "input": inp})
