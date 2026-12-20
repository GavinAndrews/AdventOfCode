import fileinput
import operator
from collections import defaultdict

# Part 1: the largest value in any register after the program runs.
#
# 1. Each line is "reg inc|dec amount if other cmp value". Registers start
#    at 0 (a defaultdict). The comparisons map onto Python's operators.
#
# Part 2: the highest value any register held at any point. Track the
# maximum after every instruction.

COMPARE = {"<": operator.lt, ">": operator.gt, "<=": operator.le, ">=": operator.ge, "==": operator.eq, "!=": operator.ne}

def read_program(path):
    return [line.split() for line in fileinput.input(path) if line.strip()]


def run(program, trace=None):
    reg = defaultdict(int)
    highest = 0
    for target, op, amount, _, other, cmp, value in program:
        applied = COMPARE[cmp](reg[other], int(value))
        if applied:
            reg[target] += int(amount) * (1 if op == "inc" else -1)
            highest = max(highest, reg[target])
        if trace is not None:
            trace(target, reg[target], applied)
    return max(reg.values()), highest


if __name__ == '__main__':
    assert run(read_program("test.txt")) == (1, 10)
    part1, part2 = run(read_program("input.txt"))
    print("Part 1:", part1)
    print("Part 2:", part2)
