"""Build handheld-halting.html for 2020 Day 8.

Loads ../day08.py (its Machine, build_memory, part1 and part2; the module
only runs part 2 under __main__) and calls them on the example (test.txt)
and on the real input:

1. Part 1: run the boot code on day08.py's Machine, which records every
   instruction pointer it executes and stops the first time one repeats;
   the answer is the accumulator at that point.
2. Part 2: exactly one jmp or nop is corrupt. part2() flips each one in turn
   on a copy of the program and runs it, until a run steps off the end of
   the program (overrun) instead of looping; the answer is that run's
   accumulator.

The program and both answers are injected; the page runs the machine itself
and checks both answers.
"""
import contextlib
import io
import json
import os
import re
import runpy

HERE = os.path.dirname(os.path.abspath(__file__))
DAY_DIR = os.path.dirname(HERE)
NS = runpy.run_path(os.path.join(DAY_DIR, "day08.py"))


def dataset(name):
    memory = NS["build_memory"](os.path.join(DAY_DIR, name))
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        m = NS["build_machine"]([row[:] for row in memory])
        p1 = m.run_to_halt_or_io([], suspend_on_io=False, debug=False)  # step 1
        assert m.loop_detected
        p2 = NS["part2"]([row[:] for row in memory])  # step 2
    return {"program": [[op, int(arg)] for op, arg in memory], "answers": [p1, p2]}


ex = dataset("test.txt")
assert ex["answers"] == [5, 8], ex["answers"]
inp = dataset("input.txt")
recorded = [int(x) for x in re.findall(r"Your puzzle answer was (\d+)", open(os.path.join(DAY_DIR, "day08.txt"), encoding="utf-8").read())]
assert inp["answers"] == recorded, (inp["answers"], recorded)
print("example", ex["answers"], "input", inp["answers"])
data = {"example": ex, "input": inp}
html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/null", json.dumps(data, separators=(",", ":")))
out = os.path.join(HERE, "handheld-halting.html")
open(out, "w", encoding="utf-8", newline="\n").write(html)
print("wrote", out, f"({len(html):,} bytes)")
