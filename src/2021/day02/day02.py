import fileinput

lines = list(fileinput.input(files="input.txt"))

lines = list(map(lambda l: l.strip().split(" "), lines))


def part1():
    x = 0
    d = 0
    for a, b in lines:
        if "forward" == a:
            x += int(b)
        if "up" == a:
            d -= int(b)
        if "down" == a:
            d += int(b)
    print(f"Part1: Horizontal {x} Depth {d} Answer {x * d}")


def part2():
    aim = 0
    x = 0
    d = 0
    for a, b in lines:
        if "forward" == a:
            x += int(b)
            d += aim * int(b)
        if "up" == a:
            aim -= int(b)
        if "down" == a:
            aim += int(b)
    print(f"Part2: Horizontal {x} Depth {d} Answer {x * d}")


part1()
part2()
