"""Build polymer.html: run ../day14.py on the example and on the real input, then follow its step 1 (pair counts) for 40
steps with its template and rules, recording the pair and letter counts after each step (as strings;
they pass 2^53). The page checks its own steps against these and the printed answers.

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
SCRIPT = os.path.join(DAY_DIR, "day14.py")


def solve(input_path):
    """Run day14.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "polymer.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


from collections import Counter


def dataset(name, path):
    ns, printed = solve(path)
    template, rules = ns["template"], ns["rules"]
    got = [int(printed["Part 1"]), int(printed["Part 2"])]
    if name == "example":
        assert got == [1588, 2188189693529], got
    pairs = Counter(a + b for a, b in zip(template, template[1:]))
    steps = []
    for s in range(41):
        letters = Counter({template[-1]: 1})
        for p, n in pairs.items():
            letters[p[0]] += n
        steps.append({"pairs": {p: str(n) for p, n in pairs.items()}, "letters": {k: str(v) for k, v in letters.items()}})
        if s in (10, 40):
            c = letters.most_common()
            assert c[0][1] - c[-1][1] == got[0 if s == 10 else 1]
        nxt = Counter()
        for p, n in pairs.items():  # day14.py's step 1
            nxt[p[0] + rules[p]] += n
            nxt[rules[p] + p[1]] += n
        pairs = nxt
    print(name, got)
    return {"name": name, "template": template, "rules": rules, "steps": steps, "answers": [str(g) for g in got]}


write({"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
       "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))})
