import fileinput
from collections import deque

# Part 1: the first frequency recovered (rcv with a non-zero register gives
# back the last sound played).
#
# 1. A small machine: set, add, mul, mod, jgz (jump if greater than zero),
#    snd (play a sound) and rcv. Run it until the first rcv whose register
#    is not 0.
#
# Part 2: snd and rcv really send and receive between two copies of the
# program (p = 0 and p = 1). How many values does program 1 send?
#
# 2. Each copy runs until it has to wait on an empty queue. Alternate
#    between them; when both are waiting (or finished), it's deadlock.


def read_program(path):
    return [line.split() for line in fileinput.input(path) if line.strip()]


class Machine:
    def __init__(self, program, pid):
        self.program = program
        self.reg = {"p": pid}
        self.pc, self.inbox, self.sent, self.waiting = 0, deque(), 0, False

    def val(self, x):
        return self.reg.get(x, 0) if x.isalpha() else int(x)

    def run(self, other=None):
        """Run until blocked on rcv or finished. With other=None, part 1 rules: return the recovered sound."""
        last_sound = None
        program = self.program
        while 0 <= self.pc < len(program):
            op, x, *rest = program[self.pc]
            y = self.val(rest[0]) if rest else None
            if op == "set":
                self.reg[x] = y
            elif op == "add":
                self.reg[x] = self.val(x) + y
            elif op == "mul":
                self.reg[x] = self.val(x) * y
            elif op == "mod":
                self.reg[x] = self.val(x) % y
            elif op == "jgz" and self.val(x) > 0:
                self.pc += y
                continue
            elif op == "snd":
                if other is None:
                    last_sound = self.val(x)
                else:
                    other.inbox.append(self.val(x))
                    self.sent += 1
            elif op == "rcv":
                if other is None:
                    if self.val(x):
                        return last_sound
                elif self.inbox:
                    self.reg[x] = self.inbox.popleft()
                else:
                    self.waiting = True
                    return None
            self.pc += 1
        self.waiting = True  # finished: counts as stuck for good
        return None


def part1(program):
    return Machine(program, 0).run()


def part2(program, trace=None):
    a, b = Machine(program, 0), Machine(program, 1)  # step 2
    while True:
        a.run(b)
        b.run(a)
        if trace is not None:
            trace(a, b)
        if not a.inbox and not b.inbox:
            break
    return b.sent


if __name__ == '__main__':
    assert part1(read_program("test.txt")) == 4 and part2(read_program("test2.txt")) == 3
    program = read_program("input.txt")
    print("Part 1:", part1(program))
    print("Part 2:", part2(program))
