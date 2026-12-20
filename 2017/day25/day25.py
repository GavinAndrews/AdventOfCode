import fileinput
import re

# Part 1 (the only part): the diagnostic checksum: the number of 1s on the
# tape after the given number of steps of the Turing machine.
#
# 1. Read the blueprint: the start state, the step count, and for every
#    state and current value, what to write, which way to move and which
#    state comes next.
# 2. Run it with the tape as a set of the positions holding 1 (it starts all
#    0 and is unbounded both ways).

def read_blueprint(path):
    text = "".join(fileinput.input(path))
    start = re.search(r"Begin in state (\w)", text)[1]
    steps = int(re.search(r"after (\d+) steps", text)[1])
    rules = {}
    for state, body in re.findall(r"In state (\w):(.*?)(?=In state|\Z)", text, re.S):  # step 1
        for value, write, move, nxt in re.findall(r"value is (\d):\s*- Write the value (\d)\.\s*- Move one slot to the (left|right)\.\s*- Continue with state (\w)", body):
            rules[state, int(value)] = (int(write), 1 if move == "right" else -1, nxt)
    return start, steps, rules


def run(start, steps, rules, trace=None):
    ones, pos, state = set(), 0, start
    for _ in range(steps):  # step 2
        if trace is not None:
            trace(pos, state, ones)
        write, move, state = rules[state, pos in ones]
        if write:
            ones.add(pos)
        else:
            ones.discard(pos)
        pos += move
    return len(ones)


if __name__ == '__main__':
    assert run(*read_blueprint("test.txt")) == 3
    print("Part 1:", run(*read_blueprint("input.txt")))
