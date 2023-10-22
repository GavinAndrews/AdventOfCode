import fileinput
import re


class Monkey:
    def __init__(self, lines):
        z = re.match(r"Monkey (\d+):", lines[0])
        self.n = z.group(1)
        z = re.match(r".*Starting items: (.*)", lines[1].strip())
        self.items = list(map(lambda s: int(s), z.group(1).split(",")))
        z = re.match(r".*Operation: new = old ([+*]) (\d+|old)", lines[2].strip())
        self.op = z.group(1)
        self.arg = z.group(2) if z.group(2) == "old" else int(z.group(2))
        z = re.match(r".*Test: divisible by (\d+)", lines[3].strip())
        self.divider = int(z.group(1))
        z = re.match(r".*If true: throw to monkey (\d+)", lines[4].strip())
        self.monkey_true = int(z.group(1))
        z = re.match(r".*If false: throw to monkey (\d+)", lines[5].strip())
        self.monkey_false = int(z.group(1))
        self.inspections = 0

    def __str__(self) -> str:
        return f"Monkey: {self.n}, Items={self.items}, Op={self.op}, Arg={self.arg}, Divider={self.divider}, " \
               f"True={self.monkey_true}, False={self.monkey_false}, Inspections={self.inspections}"

    def turn(self, monkeys, modulus=None):
        new_items = list()
        for item in self.items:
            n = item
            arg = n if self.arg == "old" else self.arg
            n = n * arg if self.op == "*" else n + arg
            if modulus is None:
                n = int(n / 3)
            else:
                n = n % modulus
            if n % self.divider == 0:
                target = self.monkey_true
            else:
                target = self.monkey_false
            monkeys[target].items.append(n)
            self.inspections = self.inspections + 1
        self.items = new_items


def part_1(lines):
    monkeys = list()
    for i, l in enumerate(lines):
        if l.find("Monkey ") == 0:
            m = Monkey(lines[i:i + 6])
            monkeys.append(m)

    # One Round
    for r in range(0, 20):
        for m in monkeys:
            m.turn(monkeys)

    inspections = sorted(list(map(lambda m: m.inspections, monkeys)), reverse=True)
    product = inspections[0] * inspections[1]
    print(product)
    return product


def part_2(lines):
    monkeys = list()
    for i, l in enumerate(lines):
        if l.find("Monkey ") == 0:
            m = Monkey(lines[i:i + 6])
            monkeys.append(m)

    modulus = 1
    for m in monkeys:
        modulus = modulus * m.divider

    # One Round
    for r in range(0, 10000):
        for m in monkeys:
            m.turn(monkeys, modulus)

    inspections = sorted(list(map(lambda m: m.inspections, monkeys)), reverse=True)
    # print(inspections)
    product = inspections[0] * inspections[1]
    print(product)
    return product


lines = list(map(lambda s: s.strip(), fileinput.input(files="input.txt")))

assert part_1(lines) == 88208
assert part_2(lines) == 21115867968
