import fileinput
import heapq
from collections import deque

# Regions are separated by blank lines.
regions, current = [], []
for line in fileinput.input("input.txt"):
    line = line.rstrip("\n")
    if line.strip():
        current.append(line)
    elif current:
        regions.append(current)
        current = []
if current:
    regions.append(current)

MOVES = ((-1, 0), (1, 0), (0, -1), (0, 1))  # U D L R


# Preprocessing shared by both parts.
#
# 1. Number the open tiles (., @, S) of a region and build a move table:
#    nxt[i][d] is where a robot on tile i ends up after instruction d. A robot
#    facing a crystal stays where it is, so a blocked move maps i -> i.
# 2. Run one BFS outward from every shelter at once. That gives dist[i], the
#    number of moves from tile i to the shelter it can reach.
#
# Structure of the input (checked by flood fill on the example and the real
# input). The crystals split every region into sealed pockets, one per robot,
# and each pocket holds exactly one robot and one shelter. Each pocket is also
# a tree: it has exactly one fewer connection than tiles, so there are no loops.
# Consequences:
#   - a robot can only ever reach its own shelter, so there is no assignment
#     problem (which robot takes which shelter);
#   - two robots can never meet, so the "no two robots on one tile" rule never
#     applies;
#   - the multi-source BFS distance is the distance to that robot's own shelter.
def prepare(grid):
    height, width = len(grid), len(grid[0])
    cells = [(r, c) for r in range(height) for c in range(width) if grid[r][c] != "#"]
    index = {cell: i for i, cell in enumerate(cells)}
    nxt = [[index.get((r + dr, c + dc), i) for dr, dc in MOVES] for i, (r, c) in enumerate(cells)]

    dist = [None] * len(cells)
    queue = deque()
    for i, (r, c) in enumerate(cells):
        if grid[r][c] == "S":
            dist[i] = 0
            queue.append(i)
    while queue:
        i = queue.popleft()
        for j in nxt[i]:
            if dist[j] is None:
                dist[j] = dist[i] + 1
                queue.append(j)

    robots = tuple(i for i, (r, c) in enumerate(cells) if grid[r][c] == "@")
    return nxt, dist, robots


# Part 1: robots are instructed one at a time.
#
# 1. Robots are independent (preprocessing above): none can block another and
#    each has only one shelter it can reach.
# 2. So moving the robots one after another, each along its shortest route, is
#    optimal, and the region's minimum is the sum of the robots' distances.
# 3. The answer is the product of those sums over all regions.
#    Example: 28 * 36 * 48 = 48384.
def part1(grid):
    _, dist, robots = prepare(grid)
    return sum(dist[r] for r in robots)


# Part 2: broadcast mode. Every instruction goes to all robots in the region,
# and a robot facing a crystal ignores it.
#
# 1. The robots now move in lockstep, so they are no longer independent. A
#    move one robot needs pushes the others too, which may undo their progress.
#    Walls are what make it possible at all: a robot facing a wall ignores the
#    instruction, so robots can be shifted relative to each other.
# 2. Why the solo paths can't simply be merged: in example region 1 they are
#    8, 8 and 12 moves, but the minimum is 21. Merging and patching conflicts
#    doesn't tell you the cheapest fix, because that depends on exactly where
#    the walls are.
# 3. So search the joint state: the tuple of every robot's tile. Each
#    instruction (U/D/L/R) maps a state to the next state via nxt. The goal is
#    any state where every robot is on a shelter at the same moment (a robot
#    in a shelter still obeys moves, so it may leave and have to come back).
# 4. A plain BFS over joint states is exact but too slow. Region 0 of the real
#    input alone reaches 588k states, and the 12-robot region didn't finish.
# 5. A* with h(state) = max over robots of dist[robot]. Each instruction moves
#    a robot at most one step, so it gets at most one step closer to its
#    shelter. The furthest robot therefore needs at least h more instructions:
#    h never overestimates, so A* still returns the true minimum. h is 0 exactly
#    when every robot is in a shelter, so the first goal popped is optimal.
#    This is the "use the known paths" idea, used as a guide for the search
#    rather than as the answer.
# 6. It explores roughly 11k-150k states per region (about 3 s for the whole
#    input). Example: 21 * 16 * 34 = 11424.
def part2(grid):
    nxt, dist, start = prepare(grid)

    def h(state):
        return max(dist[x] for x in state)

    best = {start: 0}
    heap = [(h(start), 0, start)]
    while heap:
        f, g, state = heapq.heappop(heap)
        if g > best[state]:
            continue  # stale heap entry
        if f == g:  # h == 0: every robot is in a shelter (step 5)
            return g
        for d in range(4):
            new = tuple(nxt[x][d] for x in state)
            if g + 1 < best.get(new, float("inf")):
                best[new] = g + 1
                heapq.heappush(heap, (g + 1 + h(new), g + 1, new))
    raise ValueError("no solution")


answer1 = answer2 = 1
for grid in regions:
    answer1 *= part1(grid)
    answer2 *= part2(grid)

print("Part 1:", answer1)
print("Part 2:", answer2)
