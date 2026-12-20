# Part 1: the lowest positive value for register a that makes the program
# send a clock signal, 0, 1, 0, 1, ... forever.
#
# 1. Run the assembunny program (cpy, inc, dec, jnz, out) with a set to
#    1, 2, 3, ... in turn.
# 2. Check each output as it comes: it must be 0, then 1, then 0, ... The
#    first wrong value ends that run.
# 3. "Forever" can't be run, but it can be proved. Every time the program
#    outputs, note its whole state (program counter and registers) with
#    the output count's parity. If the same state comes round again at the
#    same parity, the program is in a loop that will repeat the same
#    alternating signal forever.
#
# Reading the program shows why the answer is what it is. It first sets
# d = a + 7 * 365, then repeatedly halves d, sending out each remainder:
# d's bits, lowest first, over and over. So d must be 0b101010101010 (2730),
# the first number of that pattern bigger than 2555: a = 2730 - 2555.


def read_program(path):
    with open(path) as f:
        return [line.split() for line in f if line.strip()]


def value(regs, x):
    return regs[x] if x in regs else int(x)


def signal(program, a, trace=None):
    """Run with register a set; True if the output is a clock signal forever.

    trace(output) sees each output value as it comes.
    """
    regs = {"a": a, "b": 0, "c": 0, "d": 0}
    pc, sent, seen = 0, 0, set()
    while 0 <= pc < len(program):
        op, *args = program[pc]
        if op == "cpy":
            if args[1] in regs:
                regs[args[1]] = value(regs, args[0])
        elif op == "inc":
            regs[args[0]] += 1
        elif op == "dec":
            regs[args[0]] -= 1
        elif op == "jnz":
            if value(regs, args[0]) != 0:
                pc += value(regs, args[1])
                continue
        elif op == "out":
            out = value(regs, args[0])
            if trace is not None:
                trace(out)
            if out != sent % 2:  # step 2
                return False
            sent += 1
            state = (pc, sent % 2, tuple(regs.values()))  # step 3
            if state in seen:
                return True
            seen.add(state)
        pc += 1
    return False


def part1(program):
    a = 1
    while not signal(program, a):  # step 1
        a += 1
    return a


if __name__ == '__main__':
    print("Part 1:", part1(read_program("input.txt")))
