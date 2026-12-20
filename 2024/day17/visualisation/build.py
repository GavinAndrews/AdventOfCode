"""Build three-bit.html: run ../day17.py on the real input and inject the program, the registers, a trace of part 1's run
(registers at every output), and every level of day17.py's part 2 search (the candidates for A that
print the last k numbers). Both answers are checked against day17.py.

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
SCRIPT = os.path.join(DAY_DIR, "day17.py")


def solve(input_path):
    """Run day17.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "three-bit.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def dataset(path):
    ns, printed = solve(path)
    program, run = ns["program"], ns["run"]
    levels = [[0]]
    for k in range(1, len(program) + 1):
        levels.append([a * 8 + b for a in levels[-1] for b in range(8) if run(a * 8 + b) == program[-k:]])
    best = min(levels[-1])
    assert ",".join(map(str, run(ns["a_start"]))) == printed["Part 1"] and str(best) == printed["Part 2"]
    assert run(best) == program
    print("input", len(program), "numbers; candidates per level", [len(l) for l in levels])
    return {"program": program, "a": ns["a_start"], "b": ns["b_start"], "c": ns["c_start"],
            "levels": [[str(v) for v in l] for l in levels], "answers": [printed["Part 1"], printed["Part 2"]]}


write(dataset(os.path.join(DAY_DIR, "input.txt")))
