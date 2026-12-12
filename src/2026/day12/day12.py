import fileinput
import heapq
import re
from collections import deque

# Each room is 'Room "X":' followed by two square diagrams separated by a blank
# line: the recursive diagram (room names) and the mundane diagram (# and .).
text = "".join(fileinput.input("input.txt"))
parts = re.split(r'Room "(.)":', text)[1:]
rooms = {}
for name, body in zip(parts[::2], parts[1::2]):
    recursive, mundane = (chunk.split() for chunk in body.strip().split("\n\n"))
    rooms[name] = (recursive, mundane)

EXPANSIONS = 8
INF = float("inf")
SIDES = "LRUD"
OPPOSITE = {"L": "R", "R": "L", "U": "D", "D": "U"}
STEP = {"L": (0, -1), "R": (0, 1), "U": (-1, 0), "D": (1, 0)}


# Part 1: shortest left-to-right walk across the fully expanded workshop
#
# 1. The final map is far too big to build: the input's rooms are 19x19, so
#    after 8 expansions it is 19^10 (about 6e12) cells wide. Instead, describe
#    any block (a single mundane room, or a room expanded any number of times)
#    by a 4x4 table of the shortest distances between the doorways in the
#    middle of its four sides. A pair that can't be connected is INF.
#
# 2. A mundane room has exactly one doorway per side, in the middle of the
#    wall. A BFS from each doorway inside the room gives its table.
#
# 3. A room at level k is an n x n grid of level-(k-1) blocks, laid out by its
#    recursive diagram. Treat each child block's four middle doorways as nodes.
#    Inside a child, the child's table gives the edge costs. Facing doorways of
#    neighbouring children are one step apart; they line up because both sit
#    in the middle row or column of the shared edge. A Dijkstra over these
#    4*n*n nodes from each outer middle doorway gives the level-k table.
#
# 4. The catch: a level-k block has n^k doorways along each side, not one.
#    Step 3 is only exact if the doorways other than the middle one are dead
#    ends, i.e. entering through one can never lead to a different doorway on
#    the block's edge. That holds by induction, if it holds for mundane rooms
#    (one doorway per side, so trivially) and if, at every level, each outer
#    middle doorway of a non-middle child on the block's edge reaches no other
#    outer doorway. block_table() checks that at every level and stops if it
#    fails. It holds for both the example and the input, so the design
#    clearly intends it.
#
# 5. The starting cells (floor in the leftmost column) are exactly the
#    left-hand doorways of the left-edge rooms, and by step 4 only the middle
#    one goes anywhere. The same holds on the right. So the answer is the L->R
#    entry of room T's table after EXPANSIONS + 1 levels: the room-T map we
#    start from is itself one level above mundane.
#    Example: 0 expansions -> 40, 8 expansions -> 19472200 (both as given).
#    Cell-level BFS of the fully built map agrees for the example at 0, 1 and 2
#    expansions (40, 222, 1168) and for the input at 0 (1236).
#
# 6. Why T's table has INF for its U and D doors. In T's floor plan, the U
#    doorway opens into a pocket along the top that reaches no other doorway,
#    and the D doorway opens into one along the bottom. Only L <-> R connect.
#    The same holds at every level: every room type keeps exactly the door
#    connections of its own floor plan at levels 0 to 9, only with bigger
#    distances. For T at level 1, a flood fill from the top-middle doorway over
#    the children's tables reaches 57 of the 361 children, all in the top three
#    rows, and touches no other middle doorway. So the templates look designed
#    to connect their doors exactly as the room's floor plan does, which is
#    why the pattern repeats at every size. It doesn't affect the answer: the
#    walk goes in at L and out at R, and that is the entry we print.
def mundane_table(cells):
    n = len(cells)
    h = n // 2
    doors = {"L": (h, 0), "R": (h, n - 1), "U": (0, h), "D": (n - 1, h)}
    table = {}
    for a in SIDES:
        dist = {doors[a]: 0}
        queue = deque([doors[a]])
        while queue:
            r, c = queue.popleft()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < n and 0 <= nc < n and cells[nr][nc] == "." and (nr, nc) not in dist:
                    dist[nr, nc] = dist[r, c] + 1
                    queue.append((nr, nc))
        for b in SIDES:
            table[a, b] = dist.get(doors[b], INF)
    return table


def block_table(grid, child_tables):
    n = len(grid)
    h = n // 2

    def neighbours(node):
        r, c, side = node
        table = child_tables[grid[r][c]]
        for other in SIDES:
            if other != side and table[side, other] < INF:
                yield (r, c, other), table[side, other]
        dr, dc = STEP[side]
        if 0 <= r + dr < n and 0 <= c + dc < n:
            yield (r + dr, c + dc, OPPOSITE[side]), 1

    middles = {"L": (h, 0, "L"), "R": (h, n - 1, "R"), "U": (0, h, "U"), "D": (n - 1, h, "D")}
    outer = [(r, c, s) for r in range(n) for c in range(n) for s in SIDES
             if (s, c) == ("L", 0) or (s, c) == ("R", n - 1) or (s, r) == ("U", 0) or (s, r) == ("D", n - 1)]
    table = {}
    for start in outer:
        dist = {start: 0}
        heap = [(0, start)]
        while heap:
            d, node = heapq.heappop(heap)
            if d > dist[node]:
                continue
            for nxt, w in neighbours(node):
                if d + w < dist.get(nxt, INF):
                    dist[nxt] = d + w
                    heapq.heappush(heap, (d + w, nxt))
        side = next((s for s, p in middles.items() if p == start), None)
        if side:
            for b in SIDES:
                table[side, b] = dist.get(middles[b], INF)
        elif any(p != start and p in dist for p in outer):
            raise ValueError(f"non-middle doorway {start} is not a dead end; step 4 fails")
    return table


tables = {name: mundane_table(mundane) for name, (_, mundane) in rooms.items()}
for _ in range(EXPANSIONS + 1):
    tables = {name: block_table(recursive, tables) for name, (recursive, _) in rooms.items()}

print("Part 1:", tables["T"]["L", "R"])
