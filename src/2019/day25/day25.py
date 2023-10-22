import itertools

import networkx as nx

INPUT_FILE = 'input.txt'

OPP_DIRS = {'east':'west', 'south':'north', 'west':'east', 'north':'south'}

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

    g = nx.DiGraph()
    curPos = 'Start'
    g.add_node(curPos, explored=True)

    input_values = []

    machine = build_machine(memory_from_file.copy())

    all_text = ""

    cmds = []

    collected = list()

    while True:
        machine.run_to_halt_or_io(input_values=input_values, suspend_on_io=True, debug=False)

        if len(machine.outputs) > 0:
            for output in machine.outputs:
                all_text = all_text + chr(output)
            machine.outputs.clear()

        if machine.is_waiting_input():

            if len(cmds) == 0:
                print(all_text)
                lines = all_text.split("\n")
                current_room = next(l.strip('=').strip() for l in lines if l.startswith('== '))
                # print(f"{lines}")
                print(f"Current Room: {current_room}")

                nx.relabel_nodes(g, {curPos: current_room}, copy=False)
                curPos = current_room

                if curPos != "Security Checkpoint":

                    doorIdx = lines.index('Doors here lead:')
                    doorEndIdx = lines.index('', doorIdx)
                    doorDirs = [l[2:] for l in lines[doorIdx:doorEndIdx] if l[0:1] == '-']

                    # print("Has dirs:", doorDirs)

                    known_dirs = [d['dir'] for s, t, d in g.edges(curPos, data=True) if 'dir' in d]
                    for dir in doorDirs:
                        if dir in known_dirs: continue
                        name = dir + ' of ' + curPos
                        g.add_node(name, explored=False)
                        g.add_edge(curPos, name, dir=dir)
                        g.add_edge(name, curPos, dir=OPP_DIRS[dir])

                if 'Items here:' in lines:
                    itemIdx = lines.index('Items here:')
                    itemEndIdx = lines.index('', itemIdx)
                    items = [l[2:] for l in lines[itemIdx:itemEndIdx] if l[0:1] == '-']
                    print("Has items:", items)
                    badItems = ['molten lava', 'escape pod', 'giant electromagnet', 'photons', 'infinite loop']
                    cmds += ['take ' + item for item in items if item not in badItems]
                    collected += [item for item in items if item not in badItems]

                # Go to nearest unexplored spot
                paths = sorted([(t, p) for t, p in nx.single_source_shortest_path(g, curPos).items() if
                                not g.nodes[t]['explored']], key=lambda x: len(x[1]))

                if len(paths) == 0:
                    if curPos == 'Security Checkpoint':
                        break
                    else:
                        # Navigate back to checkpoint
                        path = nx.shortest_path(g, curPos, 'Security Checkpoint')
                else:
                    path = paths[0][1]

                for (u, v) in zip(path[0:], path[1:]):
                    cmds += [g[u][v]['dir']]
                    curPos = v

                g.nodes[curPos]['explored'] = True

            print(cmds)
            input_values = [ord(c) for c in cmds.pop(0) + '\n']
            all_text = ""

    # Next Part
    print(f"Current Position: {curPos}, {collected}")

    for r in range(0, len(collected)):
        for keep in itertools.combinations(collected, r):
            print("#r:", r, keep)
            drop = set(collected) - set(keep)

            cmds = []
            for item in drop:
                cmds += ['drop ' + item]
            cmds += ['south']
            for item in drop:
                cmds += ['take ' + item]

            print(cmds)

            input_values = [ord(c) for cmd in cmds for c in cmd + '\n']

            while True:

                machine.run_to_halt_or_io(input_values=input_values, suspend_on_io=True, debug=False)

                if len(machine.outputs) > 0:
                    for output in machine.outputs:
                        print(chr(output),end='')
                    machine.outputs.clear()

                if machine.is_waiting_input():
                    break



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
    print(f"Part1 Answer: {part1(original_memory, True)}")
