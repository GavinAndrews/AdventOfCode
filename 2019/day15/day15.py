import sys
from collections import defaultdict, deque

# Part 1: an Intcode program drives a repair droid through an unknown maze.
# Input 1-4 moves it north, south, west or east; it replies 0 (wall, did not
# move), 1 (moved) or 2 (moved, and found the oxygen system). How few moves
# lead from the start to the oxygen system?
#
# 1. A small Intcode computer: memory is a dict defaulting to 0, the three
#    parameter modes are position, immediate and relative, and send() feeds
#    one input and runs until the next output.
# 2. Map the maze depth first: from each tile try all four directions into
#    tiles not yet known. A wall is just noted. An open tile is entered,
#    explored the same way, and then left again by the opposite move, so the
#    droid is always back where the search expects it.
# 3. With the whole map known, a breadth-first search from the start gives
#    the distance to the oxygen system.
#
# Part 2: oxygen spreads one tile a minute from the system into every
# neighbouring open tile. How many minutes until the maze is full?
#
# 4. A breadth-first search from the oxygen system: the answer is the
#    distance to the furthest open tile.

sys.setrecursionlimit(10_000)
MOVES = {1: (0, -1), 2: (0, 1), 3: (-1, 0), 4: (1, 0)}
BACK = {1: 2, 2: 1, 3: 4, 4: 3}


class Intcode:  # step 1
    def __init__(self, program):
        self.mem = defaultdict(int, enumerate(program))
        self.ip = self.base = 0

    def addr(self, n):
        mode = self.mem[self.ip] // (10 ** (n + 1)) % 10
        at = self.ip + n
        if mode == 0:
            return self.mem[at]
        if mode == 1:
            return at
        return self.base + self.mem[at]

    def send(self, value):
        """Run with one input until the next output, which is returned (None if it halts)."""
        mem = self.mem
        while True:
            op = mem[self.ip] % 100
            a = lambda n: mem[self.addr(n)]
            if op == 99:
                return None
            if op in (1, 2, 7, 8):
                x, y = a(1), a(2)
                mem[self.addr(3)] = {1: x + y, 2: x * y, 7: int(x < y), 8: int(x == y)}[op]
                self.ip += 4
            elif op == 3:
                if value is None:
                    raise RuntimeError("the program wants a second input")
                mem[self.addr(1)], value = value, None
                self.ip += 2
            elif op == 4:
                out = a(1)
                self.ip += 2
                return out
            elif op in (5, 6):
                self.ip = a(2) if (a(1) != 0) == (op == 5) else self.ip + 3
            elif op == 9:
                self.base += a(1)
                self.ip += 2
            else:
                raise ValueError(f"bad opcode {op} at {self.ip}")


def build_memory(filename):
    return [int(x) for x in open(filename).read().split(",")]


# explore maps the maze: tiles maps (x, y) to "#" wall, "." open or "O" the
# oxygen system; if trail is a list, every tile the droid stands on, in order,
# is appended to it (backtracking included)
def explore(memory, trail=None):
    droid = Intcode(memory)
    tiles = {(0, 0): "."}
    if trail is not None:
        trail.append((0, 0))

    def visit(x, y):  # step 2
        for move, (dx, dy) in MOVES.items():
            nxt = (x + dx, y + dy)
            if nxt in tiles:
                continue
            reply = droid.send(move)
            if reply == 0:
                tiles[nxt] = "#"
                continue
            tiles[nxt] = "O" if reply == 2 else "."
            if trail is not None:
                trail.append(nxt)
            visit(*nxt)
            droid.send(BACK[move])
            if trail is not None:
                trail.append((x, y))

    visit(0, 0)
    return tiles


def distances(tiles, source):  # steps 3 and 4
    dist = {source: 0}
    queue = deque([source])
    while queue:
        x, y = queue.popleft()
        for dx, dy in MOVES.values():
            nxt = (x + dx, y + dy)
            if nxt not in dist and tiles.get(nxt, "#") != "#":
                dist[nxt] = dist[x, y] + 1
                queue.append(nxt)
    return dist


def solve(tiles, start=(0, 0)):
    oxygen = next(p for p, c in tiles.items() if c == "O")
    part1 = distances(tiles, start).get(oxygen) if start else None
    return part1, max(distances(tiles, oxygen).values())


if __name__ == '__main__':
    example = {(x, y): c for y, line in enumerate(open("test.txt")) for x, c in enumerate(line) if c in "#.O"}
    assert solve(example, None)[1] == 4
    part1, part2 = solve(explore(build_memory("input.txt")))
    print("Part 1:", part1)
    print("Part 2:", part2)
