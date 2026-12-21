import fileinput
import re
import sys

# Part 1: water falls from a spring at x = 500 through sand, around veins of
# clay. How many squares does it reach, between the highest and lowest clay?
#
# 1. fall(x, y): water enters (x, y) and drops straight down until the square
#    below is clay or still water. If it drops past the lowest clay, or onto
#    water already flowing, it is lost: return False.
# 2. On something solid it spreads sideways with scan(x, y), in both
#    directions until it meets clay or a square with nothing under it. Where
#    there is nothing under it, the water falls again (step 1) from there; if
#    that fall fills up and comes to rest, the square now has support and the
#    spreading carries on.
# 3. If both sides end at clay, the whole row is still water, and the stream
#    that fed it rises one square and spreads again (step 2), until a row
#    overflows or the stream is back where it entered. fall returns True only
#    if the square it entered ends up as still water.
# 4. Every square is added to a set as it gets wet, so each is dealt with
#    once; the fill recurses only as deep as basins nest inside one another.
#
# Part 2: how much water stays once the spring stops? The still water.

sys.setrecursionlimit(10_000)


class Model:
    def __init__(self, lines):
        self.clay, self.still, self.flowing = set(), set(), set()
        for line in lines:
            if not line.strip():
                continue
            a, b0, b1 = map(int, re.findall(r"\d+", line))
            for b in range(b0, b1 + 1):
                self.clay.add((a, b) if line[0] == "x" else (b, a))
        self.x0 = min(x for x, _ in self.clay)
        self.x1 = max(x for x, _ in self.clay)
        self.y0 = min(y for _, y in self.clay)
        self.y1 = max(y for _, y in self.clay)

    def solid(self, x, y):
        return (x, y) in self.clay or (x, y) in self.still

    def fall(self, x, y):  # step 1
        if (x, y) in self.flowing:
            return False
        top = y
        self.flowing.add((x, y))
        while not self.solid(x, y + 1):
            if y + 1 > self.y1 or (x, y + 1) in self.flowing:
                return False
            y += 1
            self.flowing.add((x, y))
        while self.scan(x, y):  # step 3
            if y == top:
                return True
            y -= 1
        return False

    def scan(self, x, y):  # step 2
        ends = []
        for step in (-1, 1):
            cx, closed = x, False
            while True:
                if (cx + step, y) in self.clay:
                    closed = True
                    break
                cx += step
                self.flowing.add((cx, y))
                if not self.solid(cx, y + 1) and not self.fall(cx, y + 1):
                    break
            ends.append((cx, closed))
        (left, closed_left), (right, closed_right) = ends
        if closed_left and closed_right:
            for i in range(left, right + 1):
                self.still.add((i, y))
            return True
        return False

    def run(self, x, y):
        self.fall(x, y)

    def count_all(self):
        return sum(1 for _, y in self.still | self.flowing if self.y0 <= y <= self.y1)

    def count_still(self):
        return sum(1 for _, y in self.still if self.y0 <= y <= self.y1)


if __name__ == '__main__':
    example = Model(open("test.txt"))
    example.run(500, 0)
    assert (example.count_all(), example.count_still()) == (57, 29)
    model = Model(fileinput.input(files="input.txt"))
    model.run(500, 0)
    print("Part 1:", model.count_all())
    print("Part 2:", model.count_still())
