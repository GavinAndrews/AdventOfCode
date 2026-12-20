import fileinput
import re

lines = list(fileinput.input(files="input.txt"))

parts = lines[0].split(",")

print(parts)


def special_hash(p):
    value = 0
    for c in p:
        value += ord(c)
        value *= 17
        value %= 256
    return value


def part1():
    print(f"Part 1: {sum(special_hash(x) for x in parts)}")


def part2():
    boxes = [{} for _ in range(256)]
    for x in lines[0].split(','):
        label = re.match(r'^[a-z]+', x).group(0)
        box = boxes[special_hash(label)]
        if '=' in x:
            box[label] = int(x.split('=')[1])
        else:
            box.pop(label, None)
    print("Part 2:", sum((k + 1) * (i + 1) * v
                         for k, v in enumerate(boxes)
                         for i, v in enumerate(v.values())))


part1()
part2()
