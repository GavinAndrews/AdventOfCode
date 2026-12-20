INPUT_FILE = 'input.txt'


class Instruction:
    def isHalt(self):
        return False

    def threeArgs(self, memory, ip):
        return (memory[ip + 1], memory[ip + 2], memory[ip + 3])


class Add(Instruction):
    def opCode(self):
        return 1

    def number_of_instructions(self):
        return 4

    def execute(self, memory, ip):
        arg1, arg2, arg3 = self.threeArgs(memory, ip)
        memory[arg3] = memory[arg1] + memory[arg2]


class Multiply(Instruction):
    def opCode(self):
        return 2

    def number_of_instructions(self):
        return 4

    def execute(self, memory, ip):
        arg1, arg2, arg3 = self.threeArgs(memory, ip)
        memory[arg3] = memory[arg1] * memory[arg2]


class Halt(Instruction):
    def isHalt(self):
        return True

    def opCode(self):
        return 99

    def number_of_instructions(self):
        return 0

    def execute(self, memory, ip):
        pass


def run_program(memory, offset=0):
    ip = 0

    instructions = [ Add(), Multiply(), Halt()]

    opCodes = {}
    for i in instructions:
        opCodes[i.opCode()] = i

    while (True):
        nextOpCode = memory[ip]
        instruction = opCodes[nextOpCode]
        if instruction.isHalt():
            break
        instruction.execute(memory, ip)
        ip = ip + instruction.number_of_instructions()

    return memory[offset]


def run_program_with_noun_verb(input, noun, verb, offset=0):
    memory = list(input)
    memory[1] = noun
    memory[2] = verb
    return run_program(memory, offset)


def part1(filename):
    lines = []

    with open(filename) as fp:
        for cnt, line in enumerate(fp):
            line = line.strip()
            lines.append(line)

    original_memory = list(map(lambda x: int(x), lines[0].split(",")))
    memory = list(original_memory)

    noun = 12
    verb = 2

    return run_program_with_noun_verb(memory, noun, verb)


def solve(memory, target):
    for noun in range(0, 100):  # nouns and verbs run from 0 to 99 inclusive
        for verb in range(0, 100):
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
    print(f"Part 1: {part1(INPUT_FILE)}")
    print(f"Part 2: {part2(INPUT_FILE)}")
