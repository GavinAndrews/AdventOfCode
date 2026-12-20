import fileinput



def read_program(name):
    return [line.replace(",", "").split() for line in fileinput.input(name) if line.strip()]

# Part 1: the value in register b when the program finishes.
#
# 1. A tiny machine with registers a and b and six instructions: hlf, tpl,
#    inc change a register; jmp, jie (jump if even), jio (jump if ONE, not
#    odd) move the program counter by an offset. The program ends when the
#    counter leaves the program.
#
# Part 2: the same with a starting at 1.
#
# 2. What the program does: the first part builds a number in a (a different
#    one when a starts at 1), then the loop runs the Collatz rule on it,
#    halving when even and taking 3a + 1 when odd, counting the steps in b
#    until a reaches 1.


def run(program, a, trace=None):
    reg, pc = {"a": a, "b": 0}, 0
    while 0 <= pc < len(program):
        op, *args = program[pc]
        if trace is not None:
            trace(pc, reg)
        if op == "hlf":
            reg[args[0]] //= 2
        elif op == "tpl":
            reg[args[0]] *= 3
        elif op == "inc":
            reg[args[0]] += 1
        elif op == "jmp" or (op == "jie" and reg[args[0]] % 2 == 0) or (op == "jio" and reg[args[0]] == 1):
            pc += int(args[-1])
            continue
        pc += 1
    return reg


if __name__ == '__main__':
    assert run(read_program("test.txt"), 0)["a"] == 2
    program = read_program("input.txt")
    print("Part 1:", run(program, 0)["b"])
    print("Part 2:", run(program, 1)["b"])
