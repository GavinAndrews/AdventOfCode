import fileinput
import operator
from collections import defaultdict

program = [line.split() for line in fileinput.input("input.txt") if line.strip()]

# Part 1: the largest value in any register after the program runs.
#
# 1. Each line is "reg inc|dec amount if other cmp value". Registers start
#    at 0 (a defaultdict). The comparisons map onto Python's operators.
#
# Part 2: the highest value any register held at any point. Track the
# maximum after every instruction.

COMPARE = {"<": operator.lt, ">": operator.gt, "<=": operator.le, ">=": operator.ge, "==": operator.eq, "!=": operator.ne}

reg = defaultdict(int)
highest = 0
for target, op, amount, _, other, cmp, value in program:
    if COMPARE[cmp](reg[other], int(value)):
        reg[target] += int(amount) * (1 if op == "inc" else -1)
        highest = max(highest, reg[target])
print("Part 1:", max(reg.values()))
print("Part 2:", highest)
