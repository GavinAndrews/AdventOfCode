# Part 1: the value left in register a, starting with a = 7.
#
# 1. Assembunny: cpy, inc, dec, jnz, plus tgl x, which rewrites the
#    instruction x steps away (inc <-> dec, any other one-argument
#    instruction -> inc; jnz <-> cpy, any other two-argument one -> jnz).
#    An instruction that toggling has made invalid (cpy into a number) is
#    skipped.
# 2. The program computes a! by repeated addition: the inner loop
#        cpy b c / inc a / dec c / jnz c -2 / dec d / jnz d -5
#    adds b * d to a one at a time. Spot that block and do the
#    multiplication in one go, otherwise part 2 takes billions of steps.
#    The check uses the current instructions, so toggling can't fool it.
#
# Part 2: the same with a = 12.

MULTIPLY = [["cpy", None, None], ["inc", None], ["dec", None], ["jnz", None, "-2"], ["dec", None], ["jnz", None, "-5"]]


def read_program(path):
    with open(path) as f:
        return [line.split() for line in f if line.strip()]


def run(source, a, trace=None):
    """The value left in a; trace(pc, regs, kind, target) sees every step."""
    prog = [list(ins) for ins in source]
    reg = {"a": a, "b": 0, "c": 0, "d": 0}
    val = lambda x: reg[x] if x in reg else int(x)
    pc = 0
    while 0 <= pc < len(prog):
        here = pc
        block = prog[pc:pc + 6]
        if len(block) == 6 and all(len(i) == len(p) and i[0] == p[0] and all(q is None or q == v for q, v in zip(p[1:], i[1:])) for i, p in zip(block, MULTIPLY)):
            (_, b, c), (_, x), (_, c2), (_, c3, _), (_, d), (_, d2, _) = block
            if c == c2 == c3 and d == d2 and c in reg and d in reg and x in reg:  # step 2
                reg[x] += val(b) * reg[d]
                reg[c] = reg[d] = 0
                if trace is not None:
                    trace(pc, reg, "multiply", None)
                pc += 6
                continue
        op, *args = prog[pc]
        if op == "cpy" and args[1] in reg:
            reg[args[1]] = val(args[0])
        elif op == "inc":
            reg[args[0]] += 1
        elif op == "dec":
            reg[args[0]] -= 1
        elif op == "jnz" and val(args[0]):
            if trace is not None:
                trace(here, reg, op, None)
            pc += val(args[1])
            continue
        elif op == "tgl":
            t = pc + val(args[0])
            if 0 <= t < len(prog):  # step 1
                ins = prog[t]
                if len(ins) == 2:
                    ins[0] = "dec" if ins[0] == "inc" else "inc"
                else:
                    ins[0] = "cpy" if ins[0] == "jnz" else "jnz"
            if trace is not None:
                trace(here, reg, op, t)
            pc += 1
            continue
        if trace is not None:
            trace(here, reg, op, None)
        pc += 1
    return reg["a"]


if __name__ == '__main__':
    assert run(read_program("test.txt"), 0) == 3
    program = read_program("input.txt")
    print("Part 1:", run(program, 7))
    print("Part 2:", run(program, 12))
