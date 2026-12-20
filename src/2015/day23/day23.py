import fileinput

program = [line.replace(",", "").split() for line in fileinput.input("input.txt") if line.strip()]

# Part 1: the value in register b when the program finishes.
#
# 1. A tiny machine with registers a and b and six instructions: hlf, tpl,
#    inc change a register; jmp, jie (jump if even), jio (jump if ONE, not
#    odd) move the program counter by an offset. The program ends when the
#    counter leaves the program.
#
# Part 2: the same with a starting at 1.


def run(a):
    reg, pc = {"a": a, "b": 0}, 0
    while 0 <= pc < len(program):
        op, *args = program[pc]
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
    return reg["b"]


print("Part 1:", run(0))
print("Part 2:", run(1))
