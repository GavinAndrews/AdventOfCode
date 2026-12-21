import fileinput
import operator
import re

# Part 1: the device has 4 registers and 16 instructions, each taking A, B
# and an output register C. The manual's samples show registers before and
# after one instruction, but not which opcode number is which instruction.
# How many samples fit three or more instructions?
#
# 1. Every instruction is one of eight operations, with A and B each read
#    either as a register ("r") or as the value itself ("i"). Build the 16
#    instructions from a table of (name, operation, how A is read, how B is
#    read) rather than writing each one out.
# 2. A sample fits an instruction if running it on a copy of the "before"
#    registers gives the "after" registers.
#
# Part 2: work out every opcode's number, then run the test program from
# all-zero registers. What is register 0 at the end?
#
# 3. Each opcode starts with the instructions that fit every one of its
#    samples. In rounds, any opcode left with a single candidate is fixed,
#    and that instruction is struck from every other opcode's list, until
#    all 16 are known.

TABLE = [  # step 1: name, operation, A is a register?, B is a register?
    ("addr", operator.add, True, True), ("addi", operator.add, True, False),
    ("mulr", operator.mul, True, True), ("muli", operator.mul, True, False),
    ("banr", operator.and_, True, True), ("bani", operator.and_, True, False),
    ("borr", operator.or_, True, True), ("bori", operator.or_, True, False),
    ("setr", lambda a, b: a, True, False), ("seti", lambda a, b: a, False, False),
    ("gtir", lambda a, b: int(a > b), False, True), ("gtri", lambda a, b: int(a > b), True, False),
    ("gtrr", lambda a, b: int(a > b), True, True), ("eqir", lambda a, b: int(a == b), False, True),
    ("eqri", lambda a, b: int(a == b), True, False), ("eqrr", lambda a, b: int(a == b), True, True),
]


def instruction(name, op, a_reg, b_reg):
    def run(r, a, b, c):
        r[c] = op(r[a] if a_reg else a, r[b] if b_reg else b)
    run.__name__ = name
    return run


functions = [instruction(*row) for row in TABLE]


def parse(line):
    """The integers on a line: an instruction is opcode, A, B, C."""
    return [int(x) for x in re.findall(r"\d+", line)]


def fits(f, ins, before, after):  # step 2
    r = list(before)
    f(r, *ins[1:])
    return r == after


def behaves_like(ins, before, after):
    return sum(fits(f, ins, before, after) for f in functions)


def read_samples(lines):
    """The manual's samples as (instruction, before, after)."""
    out, before, ins = [], None, None
    for line in lines:
        if "Before" in line:
            before = parse(line)
        elif "After" in line:
            out.append((ins, before, parse(line)))
            before = None
        elif before is not None and line.strip():
            ins = parse(line)
    return out


def part1(lines):
    return sum(behaves_like(*s) >= 3 for s in read_samples(lines))


# find_opcodes maps each opcode number to its instruction; if rounds is a
# list, each round's remaining candidates (opcode -> set) are appended to it
def find_opcodes(lines, rounds=None):
    possible = {op: set(functions) for op in range(16)}
    for ins, before, after in read_samples(lines):
        possible[ins[0]] = {f for f in possible[ins[0]] if fits(f, ins, before, after)}
    opcodes = {}
    while len(opcodes) < 16:  # step 3
        taken = set(opcodes.values())
        candidates = {op: possible[op] - taken for op in range(16)}
        if rounds is not None:
            rounds.append({op: set(c) for op, c in candidates.items()})
        for op, c in candidates.items():
            if len(c) == 1:
                opcodes[op] = next(iter(c))
    return opcodes


def part2(lines):
    opcodes = find_opcodes(lines)
    start = max(i for i, x in enumerate(lines) if not x.strip()) + 1
    r = [0] * 4
    for line in lines[start:]:
        if line.strip():
            op, a, b, c = parse(line)
            opcodes[op](r, a, b, c)
    return r[0]


if __name__ == '__main__':
    example = list(open("test.txt"))
    assert behaves_like(parse(example[1]), parse(example[0]), parse(example[2])) == 3 and part1(example) == 1
    lines = list(fileinput.input(files="input.txt"))
    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
