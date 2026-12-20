"""Build scrambled-letters-and-hash.html: every letter's position through the scrambling operations, forwards for part 1 and for the password
part 2 finds.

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
SCRIPT = os.path.join(DAY_DIR, "day21.py")


def solve(input_path):
    """Run day21.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "scrambled-letters-and-hash.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day21.py's read_steps(), scramble() and part2(); scramble()'s trace hook gives the letters
# after every operation.
fns = runpy.run_path(SCRIPT)


def dataset(name, word, label, target=None):
    steps = fns["read_steps"](os.path.join(DAY_DIR, name))
    if target:
        word = fns["part2"](steps, target)
    states = [word]
    out = fns["scramble"](steps, word, lambda s: states.append("".join(s)))
    return {"label": label, "ops": [" ".join(s) for s in steps], "states": states, "answer": word if target else out,
            "start": word, "end": out}


data = {"example": dataset("test.txt", "abcde", "Example"),
        "input": dataset("input.txt", "abcdefgh", "Part 1: scramble abcdefgh"),
        "input2": dataset("input.txt", None, "Part 2: unscramble fbgdceah", target="fbgdceah")}
assert data["example"]["answer"] == "decab" and data["input"]["answer"] == "gbhcefad" and data["input2"]["answer"] == "gahedfcb"
write(data)
