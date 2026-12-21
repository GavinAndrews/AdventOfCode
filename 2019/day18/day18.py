from functools import lru_cache
from itertools import combinations

import networkx as nx
from networkx import *

#filename = "test5.txt"
filename = "input.txt"


def neighbours(x, y):
    yield x - 1, y
    yield x + 1, y
    yield x, y - 1
    yield x, y + 1


@lru_cache(maxsize=200000)
def accessible(visit_locations, current_keys):
    # Cannot pass through a door we don't have a key for
    # and a route that gives us a key we don't have on the way is undesireable since
    # we should visit that location itself first
    doors_and_keys = filter(lambda v: v != "@", visit_locations)
    for d_or_k in doors_and_keys:
        if d_or_k.lower() not in current_keys:
            return False
    return True


class Route:
    def __init__(self, start_symbol, end_symbol, length, visits):
        self.start_symbol = start_symbol
        self.end_symbol = end_symbol
        self.length = length
        self.visits = visits


def part1():
    # filename = "input.txt"

    lines = []

    with open(filename) as fp:
        for cnt, line in enumerate(fp):
            line = line.strip()
            lines.append(line)

    max_x = 0
    max_y = 0

    cells = {}

    y = 0
    for l in lines:
        x = 0
        for c in l:
            cells[(x, y)] = c
            if x > max_x:
                max_x = x
            x += 1
        if y > max_y:
            max_y = y
        y += 1

    print(max_x, max_y)

    g = nx.Graph()

    coords_by_name = {}

    # Build a Graph
    for x in range(0, max_x + 1):
        for y in range(0, max_y + 1):
            v = cells[(x, y)]
            if v == '#' or v == '.':
                continue
            g.add_node((x, y), name=v)
            coords_by_name[v] = (x, y)

    for x in range(0, max_x + 1):
        for y in range(0, max_y + 1):
            v = cells[(x, y)]
            if v == "#":
                continue
            for x2, y2 in neighbours(x, y):
                if (x2, y2) in cells:
                    v2 = cells[(x2, y2)]
                    if v2 != "#":
                        g.add_edge((x, y), (x2, y2))

    print("Combos")

    routes = list()
    route_map = dict()

    for start_symbol, end_symbol in combinations(
            sorted(filter(lambda n: n == "@" or ('a' <= n <= 'z'), coords_by_name)), 2):
        # print(a,b)

        start_location = coords_by_name[start_symbol]
        end_location = coords_by_name[end_symbol]

        path = nx.shortest_path(g, source=start_location, target=end_location)

        visits = list()

        for x, y in path:
            if (x, y) == start_location or (x, y) == end_location:
                continue
            c = cells[(x, y)]
            if c != ".":
                visits.append(c)

        print(f'From {start_symbol} to {end_symbol} = Steps {len(path) - 1}, Visits:{visits}')
        r = Route(start_symbol, end_symbol, len(path) - 1, visits)
        routes.append(r)
        route_map[(start_symbol, end_symbol)] = r
        route_map[(end_symbol, start_symbol)] = r

        # display_board_with_path(cells, end_location, max_x, max_y, path, start_location)

    # Routes from here

    class RunningTotals:
        def __init__(self):
            self.best_cost = None
            self.best_path = None

        def update_best_cost(self, cost, path):
            if self.best_cost is None or self.best_cost > cost:
                self.best_cost = cost
                self.best_path = path

    best_cost = RunningTotals()

    @lru_cache(maxsize=200000)
    def reachable_from_here(current_location, path_so_far):
        routes_from_here = filter(lambda r: (r.start_symbol == current_location or r.end_symbol == current_location)
                                            and accessible(tuple(r.visits), path_so_far)
                                            and r.start_symbol not in path_so_far[:-1]
                                            and r.end_symbol not in path_so_far[:-1], routes)
        end_symbols = set()
        for r in routes_from_here:
            if r.start_symbol != "@" and r.start_symbol != current_location:
                end_symbols.add(r.start_symbol)
            if r.end_symbol != "@" and r.end_symbol != current_location:
                end_symbols.add(r.end_symbol)
        return list(sorted(end_symbols))

    def visit(path_so_far, cost, running_total):
        # No point going down longer routes if a solution already found that is shorter
        if running_total.best_cost is not None and cost > running_total.best_cost:
            return

        current_location = path_so_far[-1]

        keys_from_here = reachable_from_here(current_location, tuple(path_so_far))
        # print(f'Current {current_location}, PathSoFar {path_so_far}, KeysFromHere {keys_from_here}')

        new_routes = False

        for next_symbol in keys_from_here:
            r = route_map[(current_location, next_symbol)]
            new_routes = True
            # print(f"Path {path_so_far},  Next Visit {next_location}")
            visit(path_so_far + [next_symbol], cost + r.length, running_total)

        if not new_routes:
            print(f"End of the Line {path_so_far}, Cost {cost}")
            running_total.update_best_cost(cost, path_so_far)

    visit(["@"], 0, best_cost)

    print(best_cost.best_cost, best_cost.best_path)

    print("Done")


def display_board_with_path(cells, key_a, max_x, max_y, path, start):
    # Print Board
    for y in range(0, max_y + 1):
        for x in range(0, max_x + 1):
            v = cells[(x, y)]
            if (x, y) != start and (x, y) != key_a and (x, y) in path:
                print("*", end="")
            else:
                print(v, end="")
        print("")


# part1() above tries every order of keys depth-first, which is too slow for the real map (it
# was left running). What follows solves both parts quickly:
#
# 1. Points of interest: the robots' starts ('@') and the keys. From each one, a breadth-first
#    search over the open tiles finds every key it can reach, how far it is, and which doors
#    stand in the way (as a bitmask: door 'C' needs key bit 2).
# 2. The search proper is Dijkstra over states (where each robot is, which keys are held).
#    From a state, any robot may go straight to any key it doesn't hold whose doors it can
#    open; the cost is that key's distance. The first time the state with every key comes off
#    the queue, its cost is the fewest steps.
# 3. Part 2: the single '@' and its four neighbours become walls, and the four diagonal tiles
#    become robots, one in each quarter of the vault. The same search, with four positions.
import heapq
from collections import deque


def read_grid(name):
    return [l.rstrip("\n") for l in open(name) if l.strip()]


def split_vault(grid):  # step 3
    g = [list(r) for r in grid]
    y, x = next((y, r.index("@")) for y, r in enumerate(g) if "@" in r)
    for dy, dx in [(0, 0), (0, 1), (0, -1), (1, 0), (-1, 0)]:
        g[y + dy][x + dx] = "#"
    for dy, dx in [(-1, -1), (-1, 1), (1, -1), (1, 1)]:
        g[y + dy][x + dx] = "@"
    return ["".join(r) for r in g]


def key_routes(grid):  # step 1
    points = {}
    for y, row in enumerate(grid):
        for x, c in enumerate(row):
            if c == "@":
                points["@%d" % len([p for p in points if p[0] == "@"])] = (x, y)
            elif c.islower():
                points[c] = (x, y)
    routes = {}
    for name, start in points.items():
        seen, todo, found = {start}, deque([(start, 0, 0)]), {}
        while todo:
            (x, y), dist, doors = todo.popleft()
            c = grid[y][x]
            if c.islower() and (x, y) != start:
                found[c] = (dist, doors)
            if c.isupper():
                doors |= 1 << (ord(c.lower()) - 97)
            for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if n not in seen and grid[n[1]][n[0]] != "#":
                    seen.add(n)
                    todo.append((n, dist + 1, doors))
        routes[name] = found
    return routes


def fewest_steps(grid):  # step 2
    routes = key_routes(grid)
    robots = tuple(sorted(p for p in routes if p[0] == "@"))
    every = 0
    for p in routes:
        if not p.startswith("@"):
            every |= 1 << (ord(p) - 97)
    queue, best = [(0, robots, 0)], {}
    while queue:
        cost, at, held = heapq.heappop(queue)
        if held == every:
            return cost
        if best.get((at, held), 1 << 60) < cost:
            continue
        for i, here in enumerate(at):
            for key, (dist, doors) in routes[here].items():
                bit = 1 << (ord(key) - 97)
                if held & bit or doors & ~held:
                    continue
                state = (at[:i] + (key,) + at[i + 1:], held | bit)
                if cost + dist < best.get(state, 1 << 60):
                    best[state] = cost + dist
                    heapq.heappush(queue, (cost + dist, state[0], state[1]))


if __name__ == '__main__':
    assert [fewest_steps(read_grid(f"test{n}.txt")) for n in ("", 2, 3, 4, 5)] == [8, 86, 132, 136, 81]
    assert [fewest_steps(read_grid(f"test{n}.txt")) for n in (6, 7, 8, 9)] == [8, 24, 32, 72]
    grid = read_grid(filename)
    print(f"Part 1: {fewest_steps(grid)}")
    print(f"Part 2: {fewest_steps(split_vault(grid))}")
