"""Build care-package.html: the arcade cabinet's screen, and the whole game of breakout played by keeping the paddle under the
ball.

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
SCRIPT = os.path.join(DAY_DIR, "day13.py")


def solve(input_path):
    """Run day13.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "care-package.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# day13.py's part2() plays the game and draws it in a window; this plays it the same way with
# its Machine and records it: the opening screen, then at each joystick input (one per frame)
# where the ball and the paddle are, the blocks broken since the last frame, and the score.
#
# Outputs come in threes (x, y, tile): tile 0 empty, 1 wall, 2 block, 3 paddle, 4 ball; and
# (-1, 0, score). The joystick rule is day13.py's: move the paddle towards the ball's x.
fns = runpy.run_path(SCRIPT)
memory = fns["build_memory"](os.path.join(DAY_DIR, "input.txt"))
blocks = fns["part1"](memory)

mem = list(memory)
mem[0] = 2
m = fns["build_machine"](mem)
screen, frames, buf, inputs = {}, [], [], []
ball = paddle = score = 0
broken, started = [], False
while True:
    m.run_to_halt_or_io(input_values=inputs, suspend_on_io=True)
    if m.halted:
        break
    if m.is_waiting_input():
        if not started:
            first = {f"{x},{y}": t for (x, y), t in screen.items()}
            started = True
        frames.append([ball[0], ball[1], paddle, score, broken])
        broken = []
        inputs.append(1 if ball[0] > paddle else -1 if ball[0] < paddle else 0)
        continue
    buf += m.outputs
    m.outputs = []
    while len(buf) >= 3:
        x, y, t = buf[:3]
        buf = buf[3:]
        if x == -1:
            score = t
            continue
        if started and screen.get((x, y)) == 2 and t == 0:
            broken.append([x, y])
        screen[(x, y)] = t
        if t == 3:
            paddle = x
        if t == 4:
            ball = (x, y)
frames.append([ball[0], ball[1], paddle, score, broken])
answers = [blocks, score]
assert answers == [380, 18647], answers
print("input", answers, len(frames), "frames")
write({"input": {"screen": first, "frames": frames, "answers": answers}})
