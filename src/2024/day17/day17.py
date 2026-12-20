import fileinput
import re

numbers = list(map(int, re.findall(r"\d+", "".join(fileinput.input("input.txt")))))
a_start, b_start, c_start, program = numbers[0], numbers[1], numbers[2], numbers[3:]

# Part 1: the program's output, comma-separated.
#
# 1. A 3-bit computer: 8 opcodes, each followed by an operand. "Combo"
#    operands 0-3 are themselves, 4-6 are registers A, B, C.
#
# Part 2: the lowest starting A that makes the program print itself.
#
# 2. The program is one loop: it prints one digit worked out from the low
#    bits of A, does A = A >> 3, and jumps back while A isn't 0 (the asserts
#    check those instructions are there). So the last digit printed depends
#    only on A's top 3 bits, the one before on the top 6, and so on.
# 3. Build A three bits at a time from the top: keep every candidate that
#    makes the program print the last k digits of itself, extend each by
#    0..7, and keep those that print the last k + 1. The smallest survivor
#    at the end is the answer.


def run(a, b=b_start, c=c_start):
    out, ip = [], 0
    while ip < len(program):
        op, x = program[ip], program[ip + 1]
        combo = [0, 1, 2, 3, a, b, c][x] if x < 7 else None
        if op == 0:
            a >>= combo
        elif op == 1:
            b ^= x
        elif op == 2:
            b = combo % 8
        elif op == 3 and a:
            ip = x
            continue
        elif op == 4:
            b ^= c
        elif op == 5:
            out.append(combo % 8)
        elif op == 6:
            b = a >> combo
        elif op == 7:
            c = a >> combo
        ip += 2
    return out


print("Part 1:", ",".join(map(str, run(a_start))))

pairs = list(zip(program[::2], program[1::2]))
assert pairs[-1] == (3, 0) and pairs.count((0, 3)) == 1 and sum(op == 3 for op, _ in pairs) == 1  # step 2
candidates = [0]
for k in range(1, len(program) + 1):  # step 3
    candidates = [a * 8 + bits for a in candidates for bits in range(8) if run(a * 8 + bits) == program[-k:]]
print("Part 2:", min(candidates))
