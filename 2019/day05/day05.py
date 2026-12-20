INPUT_FILE = 'input.txt'


class Machine():
    def __init__(self):
        self.last_output = -1
        self.ip = 0

    def append_to_outputs(self, value):
        # the diagnostic prints zeros for each test that passes, then the code: keep the latest
        self.last_output = value

    def get_last_output(self):
        return self.last_output

    def set_last_output(self, value):
        self.last_output = value

    def get_ip(self):
        return self.ip

    def set_ip(self, new_value):
        self.ip = new_value

    def advance_ip(self, increment):
        self.ip += increment


def get_modes(value):
    x = ("0000"+str(value))[::-1]
    x = "0"+x[2:]
    return list(map(lambda x: int(x), x))

def read(memory, offset, mode):
    if mode == 1:
        return memory[offset]
    else:
        location = memory[offset]
        return memory[location]


def write(memory, offset, mode, value):
    if mode == 1:
        raise ValueError
    else:
        memory[offset] = value
        return value


class Instruction:
    def isHalt(self):
        return False


class Add(Instruction):
    def opCode(self):
        return 1

    def execute(self, machine, memory, modes, input_value):
        arg1 = read(memory, machine.get_ip() + 1, modes[1])
        arg2 = read(memory, machine.get_ip() + 2, modes[2])
        arg3 = read(memory, machine.get_ip() + 3, 1)
        write(memory, arg3, modes[3], arg1+arg2)
        machine.advance_ip(4)


class Multiply(Instruction):
    def opCode(self):
        return 2

    def execute(self, machine, memory, modes, input_value):
        arg1 = read(memory, machine.get_ip() + 1, modes[1])
        arg2 = read(memory, machine.get_ip() + 2, modes[2])
        arg3 = read(memory, machine.get_ip() + 3, 1)
        write(memory, arg3, modes[3], arg1 * arg2)
        machine.advance_ip(4)


class LessThan(Instruction):
    def opCode(self):
        return 7

    def execute(self, machine, memory, modes, input_value):
        arg1 = read(memory, machine.get_ip() + 1, modes[1])
        arg2 = read(memory, machine.get_ip() + 2, modes[2])
        arg3 = read(memory, machine.get_ip() + 3, 1)
        write(memory, arg3, modes[3], 1 if arg1<arg2 else 0)
        machine.advance_ip(4)


class Equals(Instruction):
    def opCode(self):
        return 8

    def execute(self, machine, memory, modes, input_value):
        arg1 = read(memory, machine.get_ip() + 1, modes[1])
        arg2 = read(memory, machine.get_ip() + 2, modes[2])
        arg3 = read(memory, machine.get_ip() + 3, 1)
        write(memory, arg3, modes[3], 1 if arg1 == arg2 else 0)
        machine.advance_ip(4)


class Halt(Instruction):
    def isHalt(self):
        return True

    def opCode(self):
        return 99

    def execute(self, machine, memory, modes, input_value):
        pass


class StoreInput(Instruction):
    def opCode(self):
        return 3

    def execute(self, machine, memory, modes, input_value):
        arg1 = read(memory, machine.get_ip() + 1, 1)
        write(memory, arg1, 0, input_value)
        machine.advance_ip(2)

class Output(Instruction):
    def opCode(self):
        return 4

    def execute(self, machine, memory, modes, input_value):
        arg1 = read(memory, machine.get_ip() + 1, modes[1])
        print("Output: {}".format(arg1))
        machine.append_to_outputs(arg1)
        machine.advance_ip(2)


class JumpIfTrue(Instruction):
    def opCode(self):
        return 5

    def execute(self, machine, memory, modes, input_value):
        arg1 = read(memory, machine.get_ip() + 1, modes[1])
        arg2 = read(memory, machine.get_ip() + 2, modes[2])
        if arg1 != 0:
            machine.set_ip(arg2)
        else:
            machine.advance_ip(3)


class JumpIfFalse(Instruction):
    def opCode(self):
        return 6

    def execute(self, machine, memory, modes, input_value):
        arg1 = read(memory, machine.get_ip() + 1, modes[1])
        arg2 = read(memory, machine.get_ip() + 2, modes[2])
        if arg1 == 0:
            machine.set_ip(arg2)
        else:
            machine.advance_ip(3)


def run_program(memory, offset=0, input_value=0, return_memory=True):

    machine = Machine()

    instructions = [Add(), Multiply(), Halt(), StoreInput(), Output(), Equals(), LessThan(), JumpIfTrue(), JumpIfFalse()]

    opCodes = {}
    for i in instructions:
        opCodes[i.opCode()] = i

    while (True):
        nextOpCode = memory[machine.get_ip()] % 100
        modes = get_modes(memory[machine.get_ip()])
        instruction = opCodes[nextOpCode]
        if instruction.isHalt():
            break
        instruction.execute(machine, memory, modes, input_value)

    return memory[offset] if return_memory else machine.get_last_output()


def run_program_with_noun_verb(input, noun, verb, offset=0):
    memory = list(input)
    memory[1] = noun
    memory[2] = verb
    return run_program(memory, offset)


def part(filename, input_value):
    lines = []

    with open(filename) as fp:
        for cnt, line in enumerate(fp):
            line = line.strip()
            lines.append(line)

    original_memory = list(map(lambda x: int(x), lines[0].split(",")))
    memory = list(original_memory)
    # the answer is the diagnostic code, the program's last output
    return run_program(memory, input_value=input_value, return_memory=False)


def solve(memory, target):
    for noun in range(0, 99):
        for verb in range(0, 99):
            rc = run_program_with_noun_verb(memory, noun, verb)
            # print("Noun: {0}, Verb: {1}, RC: {2}".format(noun, verb, rc))
            if rc == target:
                return noun * 100 + verb
    return -1


def part2(filename):
    lines = []

    with open(filename) as fp:
        for cnt, line in enumerate(fp):
            line = line.strip()
            lines.append(line)

    original_memory = list(map(lambda x: int(x), lines[0].split(",")))
    memory = list(original_memory)

    return solve(memory, 19690720)


if __name__ == '__main__':
#    print(part1(INPUT_FILE))
    print(part(INPUT_FILE, 1))
    print(part(INPUT_FILE, 5))
