"""A bit-for-bit Python model of cucumbers.v, to check the logic without a
simulator: each row is an integer whose bit c is column c, and every line
below matches an assign in the Verilog.

    python model.py      (checks the example's 58, then prints the input's step)
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def read(path):
    rows = [line.strip() for line in open(path) if line.strip()]
    w, h = len(rows[0]), len(rows)
    E = [sum(1 << c for c, ch in enumerate(r) if ch == ">") for r in rows]
    S = [sum(1 << c for c, ch in enumerate(r) if ch == "v") for r in rows]
    return w, h, E, S


def run(path):
    w, h, E, S = read(path)
    mask = (1 << w) - 1
    rot_down = lambda x: ((x >> 1) | ((x & 1) << (w - 1))) & mask  # bit c <- bit c+1
    rot_up = lambda x: ((x << 1) | (x >> (w - 1))) & mask          # bit c <- bit c-1
    step = 0
    while True:
        step += 1
        e_go = [E[r] & rot_down(~(E[r] | S[r]) & mask) for r in range(h)]
        e_new = [(E[r] & ~e_go[r]) | rot_up(e_go[r]) for r in range(h)]
        s_go = [S[r] & (~(e_new[(r + 1) % h] | S[(r + 1) % h]) & mask) for r in range(h)]
        s_new = [(S[r] & ~s_go[r]) | s_go[(r - 1) % h] for r in range(h)]
        if not any(e_go) and not any(s_go):
            return step
        E, S = e_new, s_new


if __name__ == "__main__":
    assert run(os.path.join(HERE, "..", "test.txt")) == 58
    print("Part 1:", run(os.path.join(HERE, "..", "input.txt")))
