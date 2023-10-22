import copy


class Machine:
    def __init__(self, memory, offset=0, return_memory=True, name="M"):
        self.acc = 0
        self.ip = 0
        self.memory = memory
        instructions = [Nop(), Acc(), Jmp()]
        self.opCodes = {}
        for i in instructions:
            self.opCodes[i.opCode()] = i
        self.halted = False
        self.suspended = False
        self.execute_set = set()
        self.loop_detected = False
        self.overrun_detected = False
        self.program_limit = len(self.memory)

    def safe_read(self, location, arg_number):
        return self.memory[location][arg_number]

    def get_ip(self):
        return self.ip

    def set_ip(self, new_value):
        self.ip = new_value

    def advance_ip(self, increment=1):
        self.ip += increment

    def read(self, current_ip, arg_number, mode=None):
        location_value = self.safe_read(current_ip, arg_number)
        return location_value

    def run_to_halt_or_io(self, input_values, suspend_on_io=True, debug=False):
        self.wait_for_input = False
        while not self.suspended:
            ip = self.get_ip()
            if ip == self.program_limit:
                print(f"Overrun Detected")
                self.overrun_detected = True
                self.halted = True
                break
            next_op_code = self.safe_read(ip, 0)
            instruction = self.opCodes[next_op_code]
            if ip in self.execute_set:
                print(f"Inifinite Loop Detected")
                self.loop_detected = True
                self.halted = True
                break
            else:
                self.execute_set.add(ip)
            if debug:
                print("{0} : {1}".format(ip, self.memory[ip]))
            instruction.execute(self, None, input_values)
            if instruction.isHalt():
                if debug:
                    print("Halt")
                self.halted = True
                break

        return self.acc


class Instruction:
    def isHalt(self):
        return False


class Nop(Instruction):
    @staticmethod
    def opCode():
        return "nop"

    def execute(self, machine, modes, input_values):
        machine.advance_ip()


class Acc(Instruction):
    @staticmethod
    def opCode():
        return "acc"

    def execute(self, machine, modes, input_values):
        arg1 = machine.read(machine.get_ip(), 1)
        machine.acc = machine.acc + int(arg1)
        machine.advance_ip()


class Jmp(Instruction):
    @staticmethod
    def opCode():
        return "jmp"

    def execute(self, machine, modes, input_values):
        arg1 = machine.read(machine.get_ip(), 1)
        machine.advance_ip(int(arg1))



def build_machine(memory, offset=0, return_memory=True):
    machine = Machine(memory=memory, offset=offset, return_memory=return_memory)
    return machine


def run_program(machine, input_values=[], suspend_on_io=False, debug=True):
    return machine.run_to_halt_or_io(input_values, suspend_on_io=suspend_on_io, debug=debug)


def part1(memory_from_file):
    machine = build_machine(memory_from_file)

    input_values = []

    while True:
        result = machine.run_to_halt_or_io(input_values=input_values, suspend_on_io=False, debug=True)
        print(result)
        if machine.halted:
            break


def part2(memory_from_file):

    for i in range(0, len(memory_from_file)):

        # print(f"Adjusting {i}")
        if memory_from_file[i][0] == "acc":
            continue

        adj_memory = copy.deepcopy(memory_from_file)

        if memory_from_file[i][0] == "nop":
            adj_memory[i][0] = "jmp"
        elif memory_from_file[i][0] == "jmp":
            adj_memory[i][0] = "nop"

        # print(adj_memory)

        machine = build_machine(adj_memory)

        input_values = []

        while True:
            result = machine.run_to_halt_or_io(input_values=input_values, suspend_on_io=False, debug=False)
            print(result)
            if machine.halted:
                if machine.overrun_detected:
                    return machine.acc
                break

    return None



def build_memory(filename):
    program = []
    with open(filename) as fp:
        for cnt, line in enumerate(fp):
            line = line.strip()
            program.append(line.split(" "))
    return program


if __name__ == '__main__':
    INPUT_FILE = 'input.txt'

    memory = build_memory(INPUT_FILE)

    print(part2(memory))
