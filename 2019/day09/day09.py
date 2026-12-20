INPUT_FILE = 'input.txt'


class Machine:
    def __init__(self, memory, offset=0, return_memory=True, name="M"):
        self.last_output = -1
        self.ip = 0
        self.relative_base = 0
        self.memory = memory
        self.offset = offset
        self.return_memory = return_memory
        self.name = name
        instructions = [Add(), Multiply(), Halt(), StoreInput(), Output(), Equals(), LessThan(), JumpIfTrue(),
                        JumpIfFalse(), AdjustRelativeBase()]
        self.opCodes = {}
        for i in instructions:
            self.opCodes[i.opCode()] = i
        self.last_output = None
        self.suspended = False
        self.outputs = []

    def append_to_outputs(self, value):
        # keep every output, and the latest one, which run_to_halt_or_io returns when return_memory is False
        self.outputs.append(value)
        self.last_output = value
        
    def safe_read(self, location):
        while location>(len(self.memory)-1):
            self.memory.append(0)
        return self.memory[location]

    def safe_write(self, location, value):
        while location>(len(self.memory)-1):
            self.memory.append(0)
        self.memory[location] = value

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
        x = ("0000" + str(value))[::-1]
        x = "0" + x[2:]
        return list(map(lambda x: int(x), x))

    def read(self, current_ip, mode):
        location_value = self.safe_read(current_ip)
        if mode == 1:
            return location_value
        elif mode == 2:
            return self.safe_read(location_value + self.relative_base)
        else:
            return self.safe_read(location_value)

    def write(self, offset, mode, value):
        if mode == 1:
            raise ValueError
        elif mode == 2:
            location = self.safe_read(offset)
            self.safe_write(location + self.relative_base, value)
        else:
            location = self.safe_read(offset)
            self.safe_write(location, value)
        return value

    def run_to_halt_or_io(self, input_values, suspend_on_io=True, debug=False):
        while not self.suspended:
            ip = self.get_ip()
            next_op_code = self.safe_read(ip) % 100
            modes = self.get_modes(self.safe_read(ip))
            instruction = self.opCodes[next_op_code]
            if debug:
                print("{0} : {1} : {2}".format(self.name, ip, instruction))
            if suspend_on_io and instruction.opCode == StoreInput.opCode and len(input_values) == 0:
                # print("Wait Input")
                break
            instruction.execute(self, modes, input_values)
            if instruction.isHalt():
                # print("Halt")
                break
            # if instruction.opCode == Output.opCode:
            #     print("Suspend Output")
            #     break

        return self.safe_read(self.offset) if self.return_memory else self.get_last_output()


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
        machine.write(machine.get_ip() + 3, modes[3], arg1 + arg2)
        machine.advance_ip(4)


class Multiply(Instruction):
    @staticmethod
    def opCode():
        return 2

    def execute(self, machine, modes, input_values):
        arg1 = machine.read(machine.get_ip() + 1, modes[1])
        arg2 = machine.read(machine.get_ip() + 2, modes[2])
        machine.write(machine.get_ip() + 3, modes[3], arg1 * arg2)
        machine.advance_ip(4)


class LessThan(Instruction):
    @staticmethod
    def opCode():
        return 7

    def execute(self, machine, modes, input_values):
        arg1 = machine.read(machine.get_ip() + 1, modes[1])
        arg2 = machine.read(machine.get_ip() + 2, modes[2])
        machine.write(machine.get_ip() + 3, modes[3], 1 if arg1 < arg2 else 0)
        machine.advance_ip(4)


class Equals(Instruction):
    @staticmethod
    def opCode():
        return 8

    def execute(self, machine, modes, input_values):
        arg1 = machine.read(machine.get_ip() + 1, modes[1])
        arg2 = machine.read(machine.get_ip() + 2, modes[2])
        machine.write(machine.get_ip() + 3, modes[3], 1 if arg1 == arg2 else 0)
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
        input_value = input_values.pop(0)
        machine.write(machine.get_ip() + 1, modes[1], input_value)
        machine.advance_ip(2)


class Output(Instruction):
    @staticmethod
    def opCode():
        return 4

    def execute(self, machine, modes, input_values):
        arg1 = machine.read(machine.get_ip() + 1, modes[1])
        print("Output: {}".format(arg1))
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


class AdjustRelativeBase(Instruction):
    @staticmethod
    def opCode():
        return 9

    def execute(self, machine, modes, input_values):
        arg1 = machine.read(machine.get_ip() + 1, modes[1])
        machine.relative_base += arg1
        #print("AdjustRelativeBase: {0}".format(arg1))
        machine.advance_ip(2)


def run_program(memory, offset=0, input_values=[], return_memory=True, debug=False):
    machine = Machine(memory=memory, offset=offset, return_memory=return_memory)
    return machine.run_to_halt_or_io(input_values, suspend_on_io=False, debug=debug)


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


def boost(filename, mode):
    """Run the BOOST program with one input (1 = test mode, 2 = sensor boost) and return its last output."""
    return run_program(read_program(filename), input_values=[mode], return_memory=False)


if __name__ == '__main__':
    print(boost(INPUT_FILE, 1))
    print(boost(INPUT_FILE, 2))
