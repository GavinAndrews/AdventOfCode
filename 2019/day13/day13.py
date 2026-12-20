from time import sleep

try:
    from graphics import *  # only for drawing the screen in a window
except ImportError:
    pass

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

    def run_to_halt_or_io(self, input_values, suspend_on_io=True, debug=False):
        self.wait_for_input = False
        while not self.suspended:
            ip = self.get_ip()
            next_op_code = self.safe_read(ip) % 100
            modes = self.get_modes(self.safe_read(ip))
            instruction = self.opCodes[next_op_code]
            if debug:
                print("{0} : {1} : {2}".format(self.name, ip, instruction))
            if suspend_on_io and instruction.opCode == StoreInput.opCode and len(input_values) == 0:
                print("Wait Input")
                self.wait_for_input = True
                break
            instruction.execute(self, modes, input_values)
            if instruction.isHalt():
                print("Halt")
                self.halted = True
                break
            if suspend_on_io and instruction.opCode == Output.opCode:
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
        # print("AdjustRelativeBase: {0}".format(arg1))
        machine.advance_ip(2)


def build_machine(memory, offset=0, return_memory=True):
    machine = Machine(memory=memory, offset=offset, return_memory=return_memory)
    return machine


def run_program(machine, input_values=[], suspend_on_io=False, debug=False):
    return machine.run_to_halt_or_io(input_values, suspend_on_io=suspend_on_io, debug=debug)


def part1(memory_from_file):
    memory = list(memory_from_file)

    input_values = []
    machine = build_machine(memory)
    machine.run_to_halt_or_io(input_values=[], suspend_on_io=False, debug=False)

    cells = []

    for i in range(0, int(len(machine.outputs) / 3)):
        x, y, c = machine.outputs[i * 3 + 0], machine.outputs[i * 3 + 1], machine.outputs[i * 3 + 2]
        cells.append((x, y, c))

    number_of_blocks = len(list(filter(lambda c: c[2] == 2, cells)))

    return number_of_blocks


def part2(memory_from_file):

    memory = list(memory_from_file)

    # Coin up machine
    memory[0] = 2

    machine = build_machine(memory)

    ball_x = 0
    paddle_x = 0

    win = GraphWin("Playing Area", 800, 600)
    text_boxes = {}
    offset_x = 20
    offset_y = 20
    size_x = 16
    size_y = 16


    buffer = []
    input_values = []
    score = 0
    while True:
        machine.run_to_halt_or_io(input_values=input_values, suspend_on_io=True, debug=False)
        if machine.halted:
            break
        if machine.is_waiting_input():
            if ball_x > paddle_x:
                paddle = 1
            elif ball_x < paddle_x:
                paddle = -1
            else:
                paddle = 0
            input_values.append(paddle)
            #sleep(1)
        else:
            for mo in machine.outputs:
                buffer.append(mo)
            machine.outputs = []
            if len(buffer) == 3:

                s = "!"
                if buffer[0] == -1:
                    buffer[0] = 20
                    buffer[1] = 30
                    score = buffer[2]
                    s = "Score "+str(score)+"     "
                else:
                    if buffer[2] == 0:
                        s = "."
                    if buffer[2] == 1:
                        s = "#"
                    if buffer[2] == 2:
                        s = "@"
                    if buffer[2] == 3:
                        s = "="
                        paddle_x = buffer[0]
                    if buffer[2] == 4:
                        s = "*"
                        ball_x = buffer[0]

                if (buffer[0], buffer[1]) not in text_boxes:
                    text = Text(Point(buffer[0] * size_x + offset_x, buffer[1] * size_y + offset_y), s)
                    text.setFace("courier")
                    text_boxes[(buffer[0], buffer[1])] = text
                    text_boxes[(buffer[0], buffer[1])].draw(win)
                else:
                    text_boxes[(buffer[0], buffer[1])].setText(s)

                buffer = []

    return score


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

    print(part1(original_memory))
    print(part2(original_memory))
