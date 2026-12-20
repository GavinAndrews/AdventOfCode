from time import sleep

try:
    from graphics import *  # only part1() draws the camera view in a window
except ImportError:
    pass
from networkx import *

INPUT_FILE = 'input.txt'

UP, DOWN, LEFT, RIGHT, SCAFFOLD, SPACE = ord('^'), ord('v'), ord('<'), ord('>'), ord('#'), ord('.')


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
    machine = build_machine(memory_from_file.copy())

    win = GraphWin("Playing Area", 800, 800)

    text_boxes = {}
    offset_x = 25
    offset_y = 25
    size_x = 16
    size_y = 16

    start_x = 0
    start_y = 0

    loc_x = start_x
    loc_y = start_y

    buffer = []
    input_values = []
    score = 0

    direction = 1

    last_highwater = 0
    highwater_count = 0

    def direction_to_angle(direction):
        if direction == UP:
            return 0
        elif direction == LEFT:
            return 270
        elif direction == RIGHT:
            return 90
        else:
            return 180

    target = None
    cells = {}

    while True:
        machine.run_to_halt_or_io(input_values=input_values, suspend_on_io=True, debug=False)
        if machine.halted:
            break
        if machine.is_waiting_input():
            break
        else:
            for c in machine.outputs:
                if c == 10:
                    loc_x = 0
                    loc_y += 1
                else:
                    cells[(loc_x, loc_y)] = c
                    paint_cell(loc_x, loc_y, offset_x, offset_y, chr(c), size_x, size_y, text_boxes, win)
                    loc_x += 1
            machine.outputs.clear()

    def neighbours(x, y):
        yield x - 1, y
        yield x + 1, y
        yield x, y - 1
        yield x, y + 1

    g = nx.Graph()

    robot_loc = None
    # Build Graph
    for c in cells:
        if cells[c[0], c[1]] in (UP, DOWN, LEFT, RIGHT):
            robot_loc = (c[0], c[1])
        if cells[(c[0], c[1])] in (UP, DOWN, LEFT, RIGHT, SCAFFOLD):
            for n in neighbours(c[0], c[1]):
                if (n[0], n[1]) in cells and cells[(n[0], n[1])] in (UP, DOWN, LEFT, RIGHT, SCAFFOLD):
                    g.add_edge((c[0], c[1]), (n[0], n[1]))

    print(f"Robot {robot_loc}")

    print(is_eulerian(g))

    current = robot_loc
    current_direction = cells[robot_loc]

    steps = list()
    last_turn = "?"

    fwd_count = 0
    done = False
    while not done:
        next_position = next_from_current_and_direction(current, current_direction)
        if (next_position[0], next_position[1]) in cells \
                and cells[(next_position[0], next_position[1])] in (UP, DOWN, LEFT, RIGHT, SCAFFOLD):
            # Advance
            fwd_count += 1
            current = next_position
        else:
            # Try and turn right
            new_direction = turn_right(current_direction)
            next_position = next_from_current_and_direction(current, new_direction)
            if (next_position[0], next_position[1]) in cells \
                    and cells[(next_position[0], next_position[1])] in (UP, DOWN, LEFT, RIGHT, SCAFFOLD):
                if fwd_count > 0:
                    steps.append(last_turn + str(fwd_count))
                last_turn = "R"
                fwd_count = 0
                current_direction = new_direction
            else:
                new_direction = turn_left(current_direction)
                next_position = next_from_current_and_direction(current, new_direction)
                if (next_position[0], next_position[1]) in cells \
                        and cells[(next_position[0], next_position[1])] in (UP, DOWN, LEFT, RIGHT, SCAFFOLD):
                    if fwd_count > 0:
                        steps.append(last_turn + str(fwd_count))
                    last_turn = "L"
                    fwd_count = 0
                    current_direction = new_direction
                else:
                    break

    if fwd_count > 0:
        steps.append(last_turn + str(fwd_count))

    print(steps)

    # [ R10 R10 R6 R4 ] [ R10 R10 L4 ] [ R10 R10 R6 R4 ] [ R4 L4 L10 L10 ] [ R10 R10 R6 R4 ] [ R10 R10 L4 ]
    #         A                B               A                  C               A               B
    # [ R4 L4 L10 L10 ] [ R10 R10 L4 ] [ R4 L4 L10 L10 ] [R10 R10 L4 ]
    #         C                B               C               B

    # Hand crafted

    MOVES = "A,B,A,C,A,B,C,B,C,B" + chr(10)

    MOVE_A = "R,10,R,10,R,6,R,4" + chr(10)
    MOVE_B = "R,10,R,10,L,4" + chr(10)
    MOVE_C = "R,4,L,4,L,10,L,10" + chr(10)

    VIDEO_FEED = "n" + chr(10)

    DATA = MOVES + MOVE_A + MOVE_B + MOVE_C + VIDEO_FEED

    input_data = list()
    for c in DATA:
        input_data.append(ord(c))

    print(input_data)

    memory2 = memory_from_file.copy()
    memory2[0] = 2

    last_output = None
    machine = build_machine(memory2)
    while True:
        machine.run_to_halt_or_io(input_values=input_data, suspend_on_io=True, debug=False)
        if machine.halted:
            break
        if machine.is_waiting_input():
            break
        else:
            for c in machine.outputs:
                last_output = c
                if c<256:
                    print(chr(c), end="")
            machine.outputs.clear()

    print(f'Dust Collected = {last_output}')
    # nx.draw(g)
    # plt.show()

    cameras = {}
    score = 0
    for c in cells:
        if cells[(c[0], c[1])] != SCAFFOLD:
            continue
        # print (c, cells[c])
        all_scaffold = True
        for n in neighbours(c[0], c[1]):
            if (n[0], n[1]) not in cells or cells[(n[0], n[1])] != SCAFFOLD:
                all_scaffold = False
        if all_scaffold:
            cameras[(c[0], c[1])] = True
            score += c[0] * c[1]
    print(f'Total Score: {score}')

    for camera in cameras:
        paint_cell(camera[0], camera[1], offset_x, offset_y, "O", size_x, size_y, text_boxes, win)

    print("DOne")

    sleep(30)


def turn_right(current_direction):
    if current_direction == UP:
        new_direction = RIGHT
    elif current_direction == RIGHT:
        new_direction = DOWN
    elif current_direction == DOWN:
        new_direction = LEFT
    else:
        new_direction = UP
    return new_direction


def turn_left(current_direction):
    if current_direction == UP:
        new_direction = LEFT
    elif current_direction == RIGHT:
        new_direction = UP
    elif current_direction == DOWN:
        new_direction = RIGHT
    else:
        new_direction = DOWN
    return new_direction


def next_from_current_and_direction(current, current_direction):
    if current_direction == UP:
        next_position = (current[0], current[1] - 1)
    elif current_direction == DOWN:
        next_position = (current[0], current[1] + 1)
    elif current_direction == LEFT:
        next_position = (current[0] - 1, current[1])
    else:  # RIGHT
        next_position = (current[0] + 1, current[1])
    return next_position


def paint_cell(paint_x, paint_y, offset_x, offset_y, s, size_x, size_y, text_boxes, win):
    if (paint_x, paint_y) not in text_boxes:
        text = Text(Point(paint_x * size_x + offset_x, paint_y * size_y + offset_y), s)
        text.setFace("courier")
        text_boxes[(paint_x, paint_y)] = text
        text_boxes[(paint_x, paint_y)].draw(win)
    else:
        text_boxes[(paint_x, paint_y)].setText(s)

        # buffer = []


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
