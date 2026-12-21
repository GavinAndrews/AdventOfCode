import fileinput
import operator

# Part 1: the device from Day 16 runs a program whose instruction pointer is
# bound to one register (#ip). What is register 0 when it halts?
#
# 1. Each instruction is an operation whose A and B are read either as
#    registers (r) or as values (i). Look the name's ending up in a table
#    instead of writing out all 16.
# 2. Before each instruction the pointer is copied into its register, and
#    after it the register (plus one) becomes the pointer, so a program can
#    jump by writing to that register. It halts when the pointer leaves the
#    program.
#
# Part 2: the same with register 0 starting at 1. It would run for ever.
#
# 3. Reading the program: it starts by jumping to a set-up block at the end
#    that builds a large number in one register, jumps back to instruction 1,
#    and then, in two nested loops, adds up every divisor of that number into
#    register 0. Starting with register 0 at 1 only makes the number larger.
# 4. So run just the set-up (until instruction 1 is about to run), take the
#    largest register as the number, and add its divisors directly, pairing
#    each divisor up to the square root with its partner.

OPS = {"add": operator.add, "mul": operator.mul, "ban": operator.and_, "bor": operator.or_,
       "set": lambda a, b: a, "gt": lambda a, b: int(a > b), "eq": lambda a, b: int(a == b)}


def make(name):  # step 1
    if name[:3] == "set":  # setr / seti: copy A; B is ignored
        a_reg, b_reg, op = name[3] == "r", False, OPS["set"]
    elif name[:2] in ("gt", "eq"):  # the two letters after give A's and B's modes
        a_reg, b_reg, op = name[2] == "r", name[3] == "r", OPS[name[:2]]
    else:  # add / mul / ban / bor: A is a register, the last letter gives B's mode
        a_reg, b_reg, op = True, name[3] == "r", OPS[name[:3]]
    return lambda r, a, b: op(r[a] if a_reg else a, r[b] if b_reg else b)


def load_program(lines):
    ip_register, program = None, []
    for line in lines:
        words = line.split()
        if not words:
            continue
        if words[0] == "#ip":
            ip_register = int(words[1])
        else:
            program.append((make(words[0]), *map(int, words[1:])))
    return ip_register, program


def run_program(ip_register, program, registers, stop_at=None):  # step 2
    ip = 0
    while 0 <= ip < len(program):
        registers[ip_register] = ip
        f, a, b, c = program[ip]
        registers[c] = f(registers, a, b)
        ip = registers[ip_register] + 1
        if ip == stop_at:
            break
    return registers


def sum_of_divisors_target(ip_register, program, r0):  # step 4
    return max(run_program(ip_register, program, [r0, 0, 0, 0, 0, 0], stop_at=1))


def divisor_sum(n):
    total, d = 0, 1
    while d * d <= n:
        if n % d == 0:
            total += d + (n // d if d * d != n else 0)
        d += 1
    return total


if __name__ == '__main__':
    assert run_program(*load_program(open("test.txt")), [0, 0, 0, 0, 0, 0]) == [6, 5, 6, 0, 0, 9]
    ip_register, program = load_program(fileinput.input(files="input.txt"))
    part1 = run_program(ip_register, program, [0] * 6)[0]
    assert part1 == divisor_sum(sum_of_divisors_target(ip_register, program, 0))  # step 3 holds for part 1
    print("Part 1:", part1)
    print("Part 2:", divisor_sum(sum_of_divisors_target(ip_register, program, 1)))
