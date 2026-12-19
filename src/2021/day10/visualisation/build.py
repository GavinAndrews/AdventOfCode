"""Build syntax-scoring.html: run ../day10.py on the example and on the real input, and inject into
template.html every line with day10.py's verdict on it (the first illegal character and where it
is, or the completion string) and both answers. The page re-reads each line itself, character by
character, to animate the stack, and checks its verdicts against these.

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
SCRIPT = os.path.join(DAY_DIR, "day10.py")


def solve(input_path):
    """Run day10.py on input_path (it reads input.txt from the current directory)."""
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


def dataset(name, input_path):
    ns, answers = solve(input_path)
    lines, results, score = ns["lines"], ns["results"], ns["autocomplete_score"]
    out = []
    for line, (kind, what, at) in zip(lines, results):
        out.append({"text": line, "kind": kind, "what": what, "at": at,
                    "score": ns["ERROR_SCORE"][what] if kind == "corrupted" else score(what)})
    assert sum(o["score"] for o in out if o["kind"] == "corrupted") == answers[0]
    inc = sorted(o["score"] for o in out if o["kind"] == "incomplete")
    assert inc[len(inc) // 2] == answers[1]
    assert all(v < 2 ** 53 for v in inc)
    print(f"{name}: {len(lines)} lines, {len(lines) - len(inc)} corrupted, {len(inc)} incomplete; answers {answers}")
    return {"name": name, "lines": out, "answers": answers}


data = {"example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
        "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))}

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "syntax-scoring.html")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("wrote", out, f"({os.path.getsize(out):,} bytes)")
