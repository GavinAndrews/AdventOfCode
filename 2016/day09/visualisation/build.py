"""Build explosives-in-cyberspace.html: the compressed file as nested markers, what each top-level piece expands to, and the running length
under both versions.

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
SCRIPT = os.path.join(DAY_DIR, "day09.py")


def solve(input_path):
    """Run day09.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "explosives-in-cyberspace.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# The solution is Kotlin (Day9.kt), and there is no Kotlin compiler here, so this build repeats it in
# Python: a marker (AxB) repeats the next A characters B times. Version 1 counts the repeated text
# as plain data; version 2 expands markers inside it too, recursively, counting lengths only, never
# building the text. For the page it parses the file into a tree of markers, recording for each its
# span in the compressed text, its depth, its repeat count and its version 2 length.
import re

MARK = re.compile(r"\((\d+)x(\d+)\)")


def expand(s, version, depth=0, offset=0, nodes=None):
    count, i = 0, 0
    while i < len(s):
        m = MARK.match(s, i)
        if not m:
            count += 1
            i += 1
            continue
        a, b = int(m.group(1)), int(m.group(2))
        body = s[m.end():m.end() + a]
        here = len(nodes) if nodes is not None else None
        if nodes is not None:
            nodes.append(None)
        inner = expand(body, version, depth + 1, offset + m.end(), nodes) if version == 2 else len(body)
        if nodes is not None:
            nodes[here] = [offset + i, offset + m.end() + a, depth, b, inner * b]
        count += inner * b
        i = m.end() + a
    return count


def top(s):
    out, i = [], 0
    while i < len(s):
        m = MARK.match(s, i)
        if not m:
            j = i
            while j < len(s) and s[j] != "(":
                j += 1
            out.append([i, j, 0, j - i, j - i])
            i = j
            continue
        a, b = int(m.group(1)), int(m.group(2))
        body = s[m.end():m.end() + a]
        out.append([i, m.end() + a, 1, a * b, expand(body, 2) * b])
        i = m.end() + a
    return out


def dataset(s, label):
    nodes = []
    v2 = expand(s, 2, nodes=nodes)
    return {"label": label, "text": s if len(s) < 200 else None, "length": len(s), "nodes": nodes, "top": top(s),
            "answers": [expand(s, 1), v2]}


tests = [l for l in open(os.path.join(DAY_DIR, "test.txt")).read().splitlines() if l]
s = open(os.path.join(DAY_DIR, "input.txt")).read().strip()
data = {f"example{i + 1}": dataset(t, f"Example {i + 1}") for i, t in enumerate(tests)}
data["input"] = dataset(s, "Your input")
assert [data[f"example{i + 1}"]["answers"][0] for i in range(8)] == [6, 7, 9, 11, 6, 18, 324, 238]
assert [data[f"example{i + 1}"]["answers"][1] for i in range(8)] == [6, 7, 9, 11, 3, 20, 241920, 445]
assert data["input"]["answers"] == [138735, 11125026826]
assert all(sum(t[3] for t in v["top"]) == v["answers"][0] and sum(t[4] for t in v["top"]) == v["answers"][1] for v in data.values())
write(data)
