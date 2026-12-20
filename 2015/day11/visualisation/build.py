"""Build corporate-policy.html: Santa's password search: the candidates tried, which rule each one breaks, and the jumps past i, o
and l.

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
SCRIPT = os.path.join(DAY_DIR, "day11.py")


def solve(input_path):
    """Run day11.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "corporate-policy.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


sol = runpy.run_path(SCRIPT)
next_password, valid = sol["next_password"], sol["valid"]


def rules(p):
    straight = any(ord(a) + 1 == ord(b) and ord(b) + 1 == ord(c) for a, b, c in zip(p, p[1:], p[2:]))
    pairs = len({a for a, b in zip(p, p[1:]) if a == b}) >= 2
    clean = not set(p) & set("iol")
    return [int(straight), int(pairs), int(clean)]


def search(start, label):
    tried = []
    answer = next_password(start, tried.append)
    n = len(tried)
    stride = max(1, n // 300)
    # each frame: [password, tried so far, without a straight, without two pairs, with i/o/l (each one a jump)]
    fails = [0, 0, 0]
    frames = []
    for i, p in enumerate(tried):
        r = rules(p)
        for j in range(3):
            fails[j] += 1 - r[j]
        if i % stride == 0 or i == n - 1:
            frames.append([p, i + 1, *fails])
    frames.append([answer, n + 1, *fails])
    assert valid(answer) and rules(answer) == [1, 1, 1]
    return {"label": label, "start": start, "answer": answer, "tried": n + 1, "frames": frames}


start = open(os.path.join(DAY_DIR, "input.txt")).read().strip()
data = {"example": search("abcdefgh", "Example: abcdefgh"), "example2": search("ghijklmn", "Example: ghijklmn")}
data["input"] = search(start, "Part 1")
data["input2"] = search(data["input"]["answer"], "Part 2")
assert data["example"]["answer"] == "abcdffaa" and data["example2"]["answer"] == "ghjaabcc"
assert data["input"]["answer"] == "cqjxxyzz" and data["input2"]["answer"] == "cqkaabcc"
write(data)
