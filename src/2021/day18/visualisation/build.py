"""Build snailfish.html: run ../day18.py on the homework example and on the real input, and
inject into template.html every addition with each reduction action it takes.

Each addition is stored as its two operands (flat [value, depth] lists, as day18.py keeps them)
and its actions in order: ["E", i] for "the pair at list positions i, i+1 explodes" and
["S", i] for "the number at position i splits". The page replays the actions itself; the build
checks that the replay gives exactly what day18.py's add() gives, and that the magnitudes match
day18.py's answers.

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
    """Run day18.py on input_path (it reads input.txt from the current directory)."""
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


def traced_add(ns, a, b):
    """day18.py's add(), recording each action; checked against add() itself."""
    number = [[v, d + 1] for v, d in a + b]
    actions = []
    while True:
        i = next((i for i, (_, d) in enumerate(number) if d > 4), None)
        if i is not None:
            assert ns["explode"](number)
            actions.append(["E", i])
            continue
        i = next((i for i, (v, _) in enumerate(number) if v >= 10), None)
        if i is None:
            break
        assert ns["split"](number)
        actions.append(["S", i])
    assert number == ns["add"](a, b)
    return number, actions


def entry(ns, label, a, b):
    result, actions = traced_add(ns, a, b)
    return result, {"label": label, "a": a, "b": b, "actions": actions,
                    "magnitude": ns["magnitude"](result), "show": ns["show"](result)}


def dataset(name, input_path):
    ns, answers = solve(input_path)
    numbers = ns["numbers"]
    chain, total = [], numbers[0]
    for k, n in enumerate(numbers[1:], start=2):
        total, e = entry(ns, f"sum of lines 1–{k}", total, n)
        chain.append(e)
    assert chain[-1]["magnitude"] == answers[0]
    best = max(((i, j) for i in range(len(numbers)) for j in range(len(numbers)) if i != j),
               key=lambda p: ns["magnitude"](ns["add"](numbers[p[0]], numbers[p[1]])))
    _, pair = entry(ns, f"line {best[0] + 1} + line {best[1] + 1}", numbers[best[0]], numbers[best[1]])
    assert pair["magnitude"] == answers[1]
    acts = [len(e["actions"]) for e in chain]
    print(f"{name}: {len(numbers)} numbers, {sum(acts)} actions over the sum (most {max(acts)} in one addition); "
          f"best pair lines {best[0] + 1} + {best[1] + 1} -> {pair['magnitude']} ({len(pair['actions'])} actions)")
    return {"name": name, "lines": [ns["show"](n) for n in numbers], "chain": chain, "pair": pair,
            "answers": answers}


ns, _ = solve(os.path.join(DAY_DIR, "test.txt"))
P = ns["parse"]
_, worked = entry(ns, "[[[[4,3],4],4],[7,[[8,4],9]]] + [1,1]", P("[[[[4,3],4],4],[7,[[8,4],9]]]"), P("[1,1]"))
assert worked["show"] == "[[[[0,7],4],[[7,8],[6,0]]],[8,1]]"
assert [k for k, _ in worked["actions"]] == ["E", "E", "S", "S", "E"]  # as the puzzle lists them

data = {"worked": worked,
        "example": dataset("example", os.path.join(DAY_DIR, "test.txt")),
        "input": dataset("input", os.path.join(DAY_DIR, "input.txt"))}

with open(os.path.join(HERE, "template.html"), encoding="utf-8-sig") as f:
    html = f.read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":"), ensure_ascii=False))
out = os.path.join(HERE, "snailfish.html")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)
print("wrote", out, f"({os.path.getsize(out):,} bytes)")
