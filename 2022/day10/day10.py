import fileinput

lines = list(map(lambda s: s.strip(), fileinput.input(files="input.txt")))


class Instruction:
    def __init__(self, instruction_string):
        self.s = instruction_string

    def __str__(self) -> str:
        return f"{self.s}"


class CPU:
    def __init__(self):
        self.cycle = 0;
        self.ip = 0
        self.x = 1

    def __str__(self) -> str:
        return f"Cycle={self.cycle} IP={self.ip} X={self.x}"

    def runOneInstruction(self, memory, callback=None):
        current = memory[self.ip]
        if current.s == "noop":
            self.cycle = self.cycle + 1
            if callback is not None:
                callback(self)
            self.ip = self.ip + 1
            return True
        elif current.s.find("addx") == 0:
            arg = int(current.s[5:])
            self.cycle = self.cycle + 1
            if callback is not None:
                callback(self)
            self.cycle = self.cycle + 1
            if callback is not None:
                callback(self)
            self.x = self.x + arg
            self.ip = self.ip + 1
            return True
        elif current.s == "jmp 0":
            self.ip = 0
            return True
        return False


memory = list()

for l in lines:
    memory.append(Instruction(l))
memory.append(Instruction("jmp 0"))

# for i in memory:
#     print(i)

signal_strength = 0


def callback(cpu):
    global signal_strength, crt
    print(cpu)
    if cpu.cycle in (20, 60, 100, 140, 180, 220):
        signal_strength = signal_strength + cpu.cycle * cpu.x
    crt_position = (cpu.cycle - 1) % 40
    crt.append(1 if (cpu.x == crt_position or cpu.x == crt_position - 1 or cpu.x == crt_position + 1) else 0)


cpu = CPU()
crt = list()

count = 0
while cpu.cycle <= 240:
    cpu.runOneInstruction(memory, callback)

print(signal_strength)

for row in range(0, 6):
    for col in range(0, 40):
        p = crt[col + row * 40]
        p = "#" if p == 1 else " "
        print(p, end="")
    print()

# PZBGZEJB