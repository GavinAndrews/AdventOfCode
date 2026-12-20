"""Build barcodes.html: run ../day04.py on the example and on the real input and inject the barcodes with day04.py's
shortest pattern for each one and for all of them joined (part 2). The page folds a barcode into
rows of each trial length itself; it checks it finds the same patterns.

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
SCRIPT = os.path.join(DAY_DIR, "day04.py")


def solve(input_path):
    """Run day04.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "barcodes.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")




def dataset(name, path):
    ns, printed = solve(path)
    lines = [l for l in ns["lines"] if l]
    patterns = [ns["shortest_pattern"](l) for l in lines]
    merged = ns["shortest_pattern"]("".join(lines))
    assert str(sum(map(len, patterns))) == printed["lines"][-3] and str(len(merged)) == printed["lines"][-1]
    print(name, len(lines), "barcodes; part 1", sum(map(len, patterns)), "part 2", len(merged), "of", len("".join(lines)))
    return {"name": name, "lines": lines, "patterns": patterns, "merged": merged}


write({"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))})
