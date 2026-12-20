"""Build category-six.html: the 50 networked Intcode computers' packets and the NAT's wake-ups, to the first y it sends twice.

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
SCRIPT = os.path.join(DAY_DIR, "day23.py")


def solve(input_path):
    """Run day23.py on input_path (it reads input.txt from the current directory).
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
    out = os.path.join(HERE, "category-six.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("wrote", out, f"({os.path.getsize(out):,} bytes)")


# day23.py's part1() runs the network and returns one answer; this replays the same loop with
# its Machine and logs the traffic:
#
# 1. 50 machines, each given its address first. In turns, every machine runs one instruction;
#    three outputs make a packet (address, x, y), queued on that machine's input. A machine
#    that wants input with nothing queued is given -1.
# 2. Packets to 255 go to the NAT, which keeps only the last one. Part 1 is the y of the first.
# 3. When no machine has output for 10,000 rounds the network is idle, and the NAT sends its
#    packet to machine 0. Part 2 is the first y it sends twice in a row.
def run(input_path):
    ns = runpy.run_path(SCRIPT)
    memory = ns["build_memory"](input_path)
    ms = [ns["build_machine"](memory.copy()) for _ in range(50)]
    inbox = [[n] for n in range(50)]
    last_out = [0] * 50
    packets, wakes = [], []
    nat, last_y, first, step = None, None, None, 0
    while True:
        step += 1
        for n, m in enumerate(ms):
            m.run_to_halt_or_io(input_values=inbox[n], suspend_on_io=True, single_step=True)
            if m.outputs:
                last_out[n] = step
            if len(m.outputs) >= 3:
                a, x, y = m.outputs[:3]
                m.outputs = m.outputs[3:]
                packets.append([step, n, a, x, y])
                if a == 255:
                    nat = (x, y)
                    first = y if first is None else first
                else:
                    inbox[a] += [x, y]
            if m.is_waiting_input():
                inbox[n].append(-1)
        if step - max(last_out) > 10000 and len(inbox[0]) <= 1:
            last_out[0] = step
            x, y = nat
            inbox[0] += [x, y]
            wakes.append([step, x, y])
            if y == last_y:
                return {"packets": packets, "wakes": wakes, "steps": step, "answers": [first, y]}
            last_y = y


inp = run(os.path.join(DAY_DIR, "input.txt"))
assert inp["answers"] == [23259, 15742], inp["answers"]
print("input", inp["answers"], len(inp["packets"]), "packets", len(inp["wakes"]), "wakes", inp["steps"], "rounds")
write({"input": inp})
