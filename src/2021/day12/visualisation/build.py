"""Build passage-pathing.html: run ../day12.py on the three examples and on the real input, and inject
into template.html each cave map (its links) and both answers. The page lists every path itself,
so it can show them one at a time and count how often each passage is used; it checks its path
counts against day12.py's answers.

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
SCRIPT = os.path.join(DAY_DIR, "day12.py")


def solve(input_path):
    """Run day12.py on input_path (it reads input.txt from the current directory)."""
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
    printed = dict(line.split(": ") for line in out.getvalue().splitlines())
    return ns, [int(printed["Part 1"]), int(printed["Part 2"])]


def dataset(name, file):
    ns, answers = solve(os.path.join(DAY_DIR, file))
    links = ns["links"]
    edges = sorted({tuple(sorted((a, b))) for a in links for b in links[a]})
    print(f"{name}: {len(links)} caves, {len(edges)} passages; answers {answers}")
    return {"name": name, "edges": edges, "answers": answers}


data = {"ex1": dataset("example 1", "test.txt"), "ex2": dataset("example 2", "test2.txt"),
        "ex3": dataset("example 3", "test3.txt"), "input": dataset("input", "input.txt")}

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "passage-pathing.html")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("wrote", out, f"({os.path.getsize(out):,} bytes)")
