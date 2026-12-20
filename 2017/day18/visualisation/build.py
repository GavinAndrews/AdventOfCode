"""Build duet.html: the two programs passing a list of numbers back and forth, round by round, until both wait for good.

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
SCRIPT = os.path.join(DAY_DIR, "day18.py")


def solve(input_path):
    """Run day18.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "duet.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# Calls day18.py's read_program(), part1() and part2(). After each round of part2() (program 0 runs,
# then program 1), program 0's inbox holds exactly what program 1 sent that round, so the trace hook
# copies it, along with both send counts.
fns = runpy.run_path(SCRIPT)


def dataset(name, p1=True, p2=True):
    prog = fns["read_program"](os.path.join(DAY_DIR, name))
    rounds = []
    ans2 = fns["part2"](prog, lambda a, b: rounds.append({"sent": [a.sent, b.sent], "list": list(a.inbox), "pc": [a.pc, b.pc]})) if p2 else None
    return {"lines": len(prog), "rounds": rounds, "answers": [fns["part1"](prog) if p1 else None, ans2]}


data = {"example": dataset("test.txt", p2=False), "example2": dataset("test2.txt", p1=False), "input": dataset("input.txt")}
assert data["example"]["answers"][0] == 4 and data["example2"]["answers"][1] == 3 and data["input"]["answers"] == [3423, 7493]
print(len(data["input"]["rounds"]), [len(r["list"]) for r in data["input"]["rounds"][:3]])
write(data)
