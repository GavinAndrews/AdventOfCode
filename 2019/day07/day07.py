INPUT_FILE = 'input.txt'


class Machine:
    def __init__(self, memory, offset=0, return_memory=True, name="M"):
        self.last_output = -1
        self.ip = 0
        self.memory = memory
        self.offset = offset
        self.return_memory = return_memory
        self.name = name
        instructions = [Add(), Multiply(), Halt(), StoreInput(), Output(), Equals(), LessThan(), JumpIfTrue(),
                        JumpIfFalse()]
        self.opCodes = {}
        for i in instructions:
            self.opCodes[i.opCode()] = i
        self.last_output = None
        self.suspended = False
        self.outputs = []

    def append_to_outputs(self, value):
        # keep every output, and the latest one, which the run methods return when return_memory is False
        self.outputs.append(value)
        self.last_output = value

    def is_halted(self):
        return self.suspended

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

    @staticmethod
    def get_modes(value):
        x = ("0000"+str(value))[::-1]
        x = "0"+x[2:]
        return list(map(lambda x: int(x), x))

    def read(self, offset, mode):
        if mode == 1:
            return self.memory[offset]
        else:
            location = self.memory[offset]
            return self.memory[location]

    def write(self, offset, mode, value):
        if mode == 1:
            raise ValueError
        else:
            self.memory[offset] = value
            return value

    def run_to_halt(self, input_values):
        while (True):
            nextOpCode = self.memory[self.get_ip()] % 100
            modes = self.get_modes(self.memory[self.get_ip()])
            instruction = self.opCodes[nextOpCode]
            if instruction.isHalt():
                break
            instruction.execute(self, modes, input_values)

        return self.memory[self.offset] if self.return_memory else self.get_last_output()

    def run_to_halt_or_io(self, input_values):
        while not self.suspended:
            ip=self.get_ip()
            next_op_code = self.memory[ip] % 100
            modes = self.get_modes(self.memory[ip])
            instruction = self.opCodes[next_op_code]
            # print("{0} : {1} : {2}   R26={3}, R27={4}, R28={5}".format(self.name, ip, instruction, self.memory[26], self.memory[27], self.memory[28]))
            if instruction.opCode == StoreInput.opCode and len(input_values) == 0:
                #print("Wait Input")
                break
            instruction.execute(self, modes, input_values)
            if instruction.isHalt():
                #print("Halt")
                break
            # if instruction.opCode == Output.opCode:
            #     print("Suspend Output")
            #     break

        return self.memory[self.offset] if self.return_memory else self.get_last_output()


class Instruction:
    def isHalt(self):
        return False


class Add(Instruction):
    @staticmethod
    def opCode():
        return 1

    def execute(self, machine, modes, input_values):
        arg1 = machine.read(machine.get_ip() + 1, modes[1])
        arg2 = machine.read(machine.get_ip() + 2, modes[2])
        arg3 = machine.read(machine.get_ip() + 3, 1)
        machine.write(arg3, modes[3], arg1+arg2)
        machine.advance_ip(4)


class Multiply(Instruction):
    @staticmethod
    def opCode():
        return 2

    def execute(self, machine, modes, input_values):
        arg1 = machine.read(machine.get_ip() + 1, modes[1])
        arg2 = machine.read(machine.get_ip() + 2, modes[2])
        arg3 = machine.read(machine.get_ip() + 3, 1)
        machine.write(arg3, modes[3], arg1 * arg2)
        machine.advance_ip(4)


class LessThan(Instruction):
    @staticmethod
    def opCode():
        return 7

    def execute(self, machine, modes, input_values):
        arg1 = machine.read(machine.get_ip() + 1, modes[1])
        arg2 = machine.read(machine.get_ip() + 2, modes[2])
        arg3 = machine.read(machine.get_ip() + 3, 1)
        machine.write(arg3, modes[3], 1 if arg1<arg2 else 0)
        machine.advance_ip(4)


class Equals(Instruction):
    @staticmethod
    def opCode():
        return 8

    def execute(self, machine, modes, input_values):
        arg1 = machine.read(machine.get_ip() + 1, modes[1])
        arg2 = machine.read(machine.get_ip() + 2, modes[2])
        arg3 = machine.read(machine.get_ip() + 3, 1)
        machine.write(arg3, modes[3], 1 if arg1 == arg2 else 0)
        machine.advance_ip(4)


class Halt(Instruction):
    def isHalt(self):
        return True

    @staticmethod
    def opCode():
        return 99

    def execute(self, machine, modes, input_values):
        machine.suspended = True


class StoreInput(Instruction):
    @staticmethod
    def opCode():
        return 3

    def execute(self, machine, modes, input_values):
        arg1 = machine.read(machine.get_ip() + 1, 1)
        input_value = input_values.pop(0)
        #print("Input: R{0} <- {1}".format(arg1, input_value))
        machine.write(arg1, 0, input_value)
        machine.advance_ip(2)


class Output(Instruction):
    @staticmethod
    def opCode():
        return 4

    def execute(self, machine, modes, input_values):
        arg1 = machine.read(machine.get_ip() + 1, modes[1])
        #print("Output: {}".format(arg1))
        machine.append_to_outputs(arg1)
        machine.advance_ip(2)


class JumpIfTrue(Instruction):
    @staticmethod
    def opCode():
        return 5

    def execute(self, machine, modes, input_values):
        arg1 = machine.read(machine.get_ip() + 1, modes[1])
        arg2 = machine.read(machine.get_ip() + 2, modes[2])
        if arg1 != 0:
            machine.set_ip(arg2)
        else:
            machine.advance_ip(3)


class JumpIfFalse(Instruction):
    @staticmethod
    def opCode():
        return 6

    def execute(self, machine, modes, input_values):
        arg1 = machine.read(machine.get_ip() + 1, modes[1])
        arg2 = machine.read(machine.get_ip() + 2, modes[2])
        if arg1 == 0:
            machine.set_ip(arg2)
        else:
            machine.advance_ip(3)


def run_program(memory, offset=0, input_values=[], return_memory=True):
    machine = Machine(memory=memory, offset=offset, return_memory=return_memory)
    return machine.run_to_halt(input_values)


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
    return run_program(memory, input_values=[input_value])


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


def read_program(filename):
    with open(filename) as fp:
        return [int(x) for x in fp.read().split(",")]


def amplifiers(memory, phases):
    """Part 1: each amplifier runs once, taking its phase and the previous amplifier's output."""
    gain = 0
    for p in phases:
        gain = run_program(list(memory), input_values=[p, gain], return_memory=False)
    return gain


def feedback(memory, phases):
    """Part 2: the five amplifiers in a loop, each pausing for input, until the last one halts."""
    machines = [Machine(list(memory), return_memory=False, name="M%d" % (k + 1)) for k in range(5)]
    for m, p in zip(machines, phases):
        m.run_to_halt_or_io(input_values=[p])
    value = 0
    while True:
        for m in machines:
            value = m.run_to_halt_or_io(input_values=[value])
        if machines[-1].is_halted():
            return value


if __name__ == '__main__':
    import itertools

    def best(filename, run, phases):
        program = read_program(filename)
        return max(run(program, p) for p in itertools.permutations(phases))

    # the puzzle's examples: three for part 1, two for part 2
    for name, signal in [("test.txt", 43210), ("test2.txt", 54321), ("test3.txt", 65210)]:
        assert best(name, amplifiers, range(5)) == signal, name
    for name, signal in [("test4.txt", 139629729), ("test5.txt", 18216)]:
        assert best(name, feedback, range(5, 10)) == signal, name

    print(f"Part 1: {best(INPUT_FILE, amplifiers, range(5))}")
    print(f"Part 2: {best(INPUT_FILE, feedback, range(5, 10))}")
