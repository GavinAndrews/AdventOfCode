class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other: object) -> bool:
        return self.x == other.x and self.y == other.y

    def __hash__(self) -> int:
        return hash(self.x) * 37 + hash(self.y)


class Visit:
    def __init__(self, wire_number, step_number):
        self.wire_number = wire_number
        self.step_number = step_number

    def wire_number(self):
        return self.wire_number

    def step_number(self):
        return self.step_number


class Grid:
    def __init__(self):
        self.intersections = {}
        self.grid = {}

    def add(self, wnum, point, stepNum):
        l = self.grid.get(point, [])
        l.append(Visit(wnum, stepNum))
        self.grid[point] = l

    def compute(self):

        for k, v in self.grid.items():
            w1 = min(map(lambda v3 : v3.step_number, filter(lambda v2 : v2.wire_number == 1, v)),
                     default=None)
            w2 = min(map(lambda v3 : v3.step_number, filter(lambda v2 : v2.wire_number == 2, v)),
                     default=None)
            if w1 is not None and w2 is not None:
                self.intersections[k] = w1+w2

    def nearest(self):
        self.compute()
        distances = list(map(lambda p: abs(p.x) + abs(p.y), self.intersections.keys()))
        return min(distances)

    def least_expensive(self):
        self.compute()
        least_cost = min(self.intersections.values())

        least_cost_intersections = dict(filter(lambda item: item[1] == least_cost, self.intersections.items()))
        for k, v in least_cost_intersections.items():
            pass  # print("Least Cost Point: {0}, {1}".format(k.x, k.y))

        return least_cost


def solve(lines, part=1):
    wire = list(map(lambda x: x.split(","), lines))

    grid = Grid()

    wire_number = 0

    for w in wire:

        wire_number = wire_number + 1

        x = 0
        y = 0
        step = 0

        for i in w:
            i = i.strip()
            # print("[{0}]".format(i))
            dx = 0
            dy = 0
            if i[0] == 'R':
                dx = 1
            if i[0] == 'L':
                dx = -1
            if i[0] == 'U':
                dy = 1
            if i[0] == 'D':
                dy = -1
            n = int(i[1:])

            for j in range(0, n):
                step = step + 1
                x = x + dx
                y = y + dy
                # print("XY = {0} {1}".format(x,y))
                p = Point(x, y)
                grid.add(wire_number, p, step)

    return grid.nearest() if part == 1 else grid.least_expensive()


def part1(filename, part=1):
    lines = []

    with open(filename) as fp:
        for cnt, line in enumerate(fp):
            line = line.strip()
            lines.append(line)

    return solve(lines, part)


INPUT_FILE = 'input.txt'

if __name__ == '__main__':
    # the puzzle's three examples: distance to the nearest crossing, and fewest combined steps
    for name, near, steps in [("test.txt", 6, 30), ("test2.txt", 159, 610), ("test3.txt", 135, 410)]:
        assert part1(name) == near and part1(name, 2) == steps, name
    print(f"Part 1: {part1(INPUT_FILE)}")
    print(f"Part 2: {part1(INPUT_FILE, 2)}")
