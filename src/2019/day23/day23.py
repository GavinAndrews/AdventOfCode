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
        self.wait_for_input = False
        self.outputs = []
        self.halted = False

    def safe_read(self, location):
        while location > (len(self.memory) - 1):
            self.memory.append(0)
        return self.memory[location]

    def safe_write(self, location, value):
        while location > (len(self.memory) - 1):
            self.memory.append(0)
        self.memory[location] = value
        # print(f'Write {location}')

    def is_halted(self):
        return self.suspended

    def is_waiting_input(self):
        return self.wait_for_input

    def get_last_output(self):
        return self.outputs[0]

    def get_last_outputs_and_clear(self):
        old_outputs = self.outputs
        self.outputs = []
        return old_outputs

    def append_to_outputs(self, value):
        self.outputs.append(value)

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

    def run_to_halt_or_io(self, input_values, suspend_on_io=True, debug=False, single_step=False):
        self.wait_for_input = False
        while not self.suspended:
            ip = self.get_ip()
            next_op_code = self.safe_read(ip) % 100
            modes = self.get_modes(self.safe_read(ip))
            instruction = self.opCodes[next_op_code]
            if debug:
                print("{0} : {1} : {2}".format(self.name, ip, instruction))
            if suspend_on_io and instruction.opCode == StoreInput.opCode and len(input_values) == 0:
                if debug:
                    print("Wait Input")
                self.wait_for_input = True
                break
            instruction.execute(self, modes, input_values)
            if instruction.isHalt():
                if debug:
                    print("Halt")
                self.halted = True
                break
            if suspend_on_io and instruction.opCode == Output.opCode:
                break
            if single_step:
                break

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
        # print("Output: {}".format(arg1))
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
        # print("AdjustRelativeBase: {0}".format(arg1))
        machine.advance_ip(2)


def build_machine(memory, offset=0, return_memory=True):
    machine = Machine(memory=memory, offset=offset, return_memory=return_memory)
    return machine


def run_program(machine, input_values=[], suspend_on_io=False, debug=False):
    return machine.run_to_halt_or_io(input_values, suspend_on_io=suspend_on_io, debug=debug)


def part1(memory_from_file, is_part_one=True):

    machines = []
    machine_input_values = []
    last_output_step = []

    for n in range(0, 50):
        machine = build_machine(memory_from_file.copy())
        machines.append(machine)
        machine_input_values.append([n])
        last_output_step.append(0)

    nat_last_packet = None
    last_push = None
    step = 0

    last_y = None

    while True:

        step = step + 1

        for n in range(0, 50):
            machine = machines[n]
            machine.run_to_halt_or_io(input_values=machine_input_values[n], suspend_on_io=True, debug=False,
                                      single_step=True)

            if len(machine.outputs) > 0:
                last_output_step[n] = step

            if len(machine.outputs) >= 3:
                print(f"{n} {machine.outputs} {machine.is_waiting_input()}")
                a, b, c = machine.outputs[0:3]
                machine.outputs = machine.outputs[3:]
                if a == 255:
                    nat_last_packet = (b, c)
                    if is_part_one:
                        return c

                else:
                    machine_input_values[a].append(b)
                    machine_input_values[a].append(c)
            if machine.is_waiting_input():
                machine_input_values[n].append(-1)

        steps_since_last_output = None
        for n in range(0, 50):
            diff = step - last_output_step[n]
            if steps_since_last_output is None:
                steps_since_last_output = diff
            else:
                if diff<steps_since_last_output:
                    steps_since_last_output = diff

        if steps_since_last_output>10000:
            # Consider System Idle...
            print(f"Steps Since Last Output: {steps_since_last_output}")
            if len(machine_input_values[0]) == 0 or (len(machine_input_values[0]) == 1 and machine_input_values[0]==-1):
                last_output_step[0] = step
                x = nat_last_packet[0]
                machine_input_values[0].append(x)
                y = nat_last_packet[1]
                machine_input_values[0].append(y)
                if last_y is not None and y == last_y:
                    print(f"y {y}")
                    return y
                last_y = y



def build_memory(filename):
    lines = []
    with open(filename) as fp:
        for cnt, line in enumerate(fp):
            line = line.strip()
            lines.append(line)
    original_memory = list(map(lambda x: int(x), lines[0].split(",")))
    return original_memory


if __name__ == '__main__':
    original_memory = build_memory(INPUT_FILE)

    # print(f"Part1 Answer: {part1(original_memory)}")
    print(f"Part2 Answer: {part1(original_memory, False)}")
