from time import sleep

try:
    from graphics import *  # only part1() draws the beam in a window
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


def part1(memory_from_file):


    text_boxes = {}
    offset_x = 25
    offset_y = 25
    size_x = 16
    size_y = 16

    start_x = 0
    start_y = 0

    loc_x = start_x
    loc_y = start_y

    win = GraphWin("Playing Area", 1000, 1000)

    num = 0

    for y in range(0, 50):
        for x in range(0, 50):

            input_values = [x, y]
            machine = build_machine(memory_from_file.copy())

            while True:
                machine.run_to_halt_or_io(input_values=input_values, suspend_on_io=True, debug=False)
                if machine.halted:
                    break
                if machine.is_waiting_input():
                    break
                else:
                    print(machine.outputs)
                    output = machine.outputs[0]
                    if output == 1:
                        num += 1
                    machine.outputs.clear()
                    paint_cell(start_x+x, start_y+y, offset_x, offset_y, "#" if output == 1 else ".", size_x, size_y, text_boxes, win)


    print(num)

    print("DOne")

    # for x in range(10, 1000):
    #     y = 0
    #
    #     y_max, y_min = obtain_y_bounds(memory_from_file, x, y)
    #
    #     print (x,y_min, y_max, y_max - y_min)
    #
    #

    sleep(30)


def obtain_y_bounds(memory_from_file, x, y):
    y_min = None
    y_max = None
    done = False
    while not done:
        input_values = [x, y]
        machine = build_machine(memory_from_file.copy())

        while not done:
            machine.run_to_halt_or_io(input_values=input_values, suspend_on_io=True, debug=False)
            if machine.halted:
                break
            if machine.is_waiting_input():
                break
            else:
                # print(machine.outputs)
                output = machine.outputs[0]
                if output == 1 and y_min is None:
                    y_min = y
                if output == 0 and y_min is not None:
                    y_max = y - 1
                    done = True
                    break

                machine.outputs.clear()
            y += 1
    return y_max, y_min


def paint_cell(paint_x, paint_y, offset_x, offset_y, s, size_x, size_y, text_boxes, win):
    if (paint_x, paint_y) not in text_boxes:
        text = Text(Point(paint_x * size_x + offset_x, paint_y * size_y + offset_y), s)
        text.setFace("courier")
        text_boxes[(paint_x, paint_y)] = text
        text_boxes[(paint_x, paint_y)].draw(win)
    else:
        text_boxes[(paint_x, paint_y)].setText(s)


def build_memory(filename):
    lines = []
    with open(filename) as fp:
        for cnt, line in enumerate(fp):
            line = line.strip()
            lines.append(line)
    original_memory = list(map(lambda x: int(x), lines[0].split(",")))
    return original_memory


# Part 1 and part 2, asking the Intcode program itself (one fresh run per point):
#
# 1. in_beam(x, y) runs the drone program with inputs x and y; it outputs 1 if the point is
#    pulled by the tractor beam.
# 2. Part 1: count the points of the 50x50 square nearest the emitter that are in the beam.
# 3. Part 2: the beam is a wedge that widens away from the emitter, so in each row it is one
#    unbroken run of points, and both its edges only move right as y grows. Walk down the
#    beam's left edge: for each row y, step x right until (x, y) is in the beam. A 100x100
#    square with its bottom-left corner there fits exactly when its top-right corner,
#    (x + 99, y - 99), is in the beam too, because the rows in between are wider. The first
#    row where it fits gives the closest square; the answer is x * 10000 + (y - 99).
#    That is a few thousand runs of the program, one or two per row.


def in_beam(memory, x, y):
    machine = build_machine(memory.copy())
    machine.run_to_halt_or_io(input_values=[x, y], suspend_on_io=False)
    return machine.outputs[0] == 1


def count_beam(memory, size=50):
    return sum(in_beam(memory, x, y) for y in range(size) for x in range(size))


def closest_square(memory, size=100):
    x, y = 0, size - 1
    while True:
        start = x
        while not in_beam(memory, x, y):  # near the emitter some rows have no beam: give up on them
            x += 1
            if x > 10 * (y + 1):  # the beam is nowhere near this far out
                x = start
                break
        else:
            if in_beam(memory, x + size - 1, y - size + 1):
                return x, y - size + 1
        y += 1


if __name__ == '__main__':
    original_memory = build_memory(INPUT_FILE)
    print(f"Part 1: {count_beam(original_memory)}")
    x, y = closest_square(original_memory)
    print(f"Part 2: {x * 10000 + y}")
