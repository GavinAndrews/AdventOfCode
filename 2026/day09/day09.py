import fileinput
import sys
from collections import deque

grid = [line.strip() for line in fileinput.input("input.txt") if line.strip()]
height, width = len(grid), len(grid[0])

# The directions each trace connects in, and its base print time.
SHAPES = {"|": "UD", "-": "LR", "F": "DR", "7": "DL", "L": "UR", "J": "UL"}
COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
STEP = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
OPPOSITE = {"U": "D", "D": "U", "L": "R", "R": "L"}
DIRECTIONS = "UDLR"

# The shapes a tile could still be are kept as a 6-bit mask, one bit per shape, so a whole
# board is just a list of ints: cheap to copy when part 2 has to guess.
NAMES = list(SHAPES)
ALL = (1 << len(NAMES)) - 1
BIT = {name: 1 << i for i, name in enumerate(NAMES)}
# HAS[d]: the shapes that connect in direction d.
HAS = {d: sum(BIT[name] for name in NAMES if d in SHAPES[name]) for d in DIRECTIONS}

# Tiles are numbered r * width + c. neighbours[t][d] is the tile next to t in direction d,
# or None for the board edge or a '#', which never connect.
tiles = [r * width + c for r in range(height) for c in range(width) if grid[r][c] != "#"]
neighbours = {}
for t in tiles:
    r, c = divmod(t, width)
    neighbours[t] = {}
    for d, (dr, dc) in STEP.items():
        nr, nc = r + dr, c + dc
        inside = 0 <= nr < height and 0 <= nc < width and grid[nr][nc] != "#"
        neighbours[t][d] = nr * width + nc if inside else None

start = [0] * (height * width)
for t in tiles:
    ch = grid[t // width][t % width]
    start[t] = BIT[ch] if ch in SHAPES else ALL


# Part 1: local deduction
#
# Every tile that isn't '#' is a trace, and connects in exactly two directions. An intact
# trace has one possible shape; a damaged one ('.') starts with all six.
#
# A connection is shared by two neighbouring tiles: if one points at the other, the other
# must point back, and if one doesn't, neither does the other. So in each direction d:
#   - if the neighbour is the board edge or a '#', drop every shape that connects in d;
#   - if none of the neighbour's shapes point back, drop every shape that connects in d;
#   - if all of the neighbour's shapes point back, drop every shape that doesn't.
# Removing shapes from a tile can rule out shapes next to it, so a queue holds the tiles
# whose neighbours have changed, until nothing changes. A tile left with exactly one shape
# is deduced.
#
# This is deliberately local. Backtracking over every complete board would also find tiles
# that are only forced by the board as a whole, and so would deduce MORE than part 1
# counts: on the 10x10 example it gives 2080566 instead of the expected 1853455.


def propagate(possible, queue):
    """Narrow possible in place until nothing changes. False if some tile has no shape left."""
    queued = set(queue)
    while queue:
        t = queue.popleft()
        queued.discard(t)
        mask = possible[t]
        for d in DIRECTIONS:
            n = neighbours[t][d]
            if n is None:
                mask &= ~HAS[d]
                continue
            back = HAS[OPPOSITE[d]]
            if not possible[n] & back:
                mask &= ~HAS[d]
            elif not possible[n] & ~back:
                mask &= HAS[d]
        if mask == possible[t]:
            continue
        possible[t] = mask
        if not mask:
            return False
        for n in neighbours[t].values():
            if n is not None and n not in queued:
                queue.append(n)
                queued.add(n)
    return True


def print_time(possible):
    """Total print time of the tiles whose shape is known."""
    total = 0
    for t in tiles:
        mask = possible[t]
        if mask & (mask - 1) == 0:  # exactly one bit set
            r, c = divmod(t, width)
            # Position factor: 1, plus 1 per row down, plus 1000 per column across.
            total += COST[NAMES[mask.bit_length() - 1]] * (1 + r + 1000 * c)
    return total


part1 = start[:]
if not propagate(part1, deque(tiles)):
    raise ValueError("the board contradicts itself")
print("Part 1:", print_time(part1))


# Part 2: one closed loop
#
# Now every damaged trace must get a shape, and all the traces together must form a single
# closed loop.
#
# 1. What a complete board looks like. Once every tile has a shape, each one connects in
#    exactly two directions and every connection is matched by the neighbour. Start
#    anywhere and follow the connections: there are no dead ends and no junctions, so you
#    must come back to where you started. Any complete board is therefore a set of closed
#    loops. We need exactly ONE, through every tile. Local deduction alone can't ensure
#    that (it would happily allow two small loops side by side), so part 2 adds a rule.
#
# 2. The loop rule. A connection is "certain" when every shape the tile could still be has
#    it (a tile that could only be F or 7 certainly connects down). Follow only the certain
#    connections and you get paths: chains of tiles linked end to end.
#
#         A--+
#            |     If end A and end B are neighbours, linking them closes the path
#         B--+     into a loop.
#
#    - If the path already contains every tile, closing it is exactly what we want.
#    - Otherwise that loop would be too small: the tiles outside it could never join it.
#      So A and B must NOT connect: drop A's shapes pointing at B, and B's pointing at A.
#    - If a closed loop is already certain and doesn't cover every tile, this board is
#      impossible. That's how a wrong guess (step 4) gets thrown away.
#    The rule only looks at path ends that are next to each other, so it doesn't catch
#    every doomed board early, but the final check on a finished board catches the rest.
#
# 3. The two rules feed each other. solve() runs propagate (local deduction), then the
#    loop rule, then propagate again on the neighbours of whatever the loop rule changed,
#    and so on. Deduction makes connections certain, so paths grow and new ends land next
#    to each other; the loop rule rules out shapes, so deduction can settle more tiles
#    nearby. This stops when a full round changes nothing.
#
# 4. Guessing (backtracking) only when stuck. If tiles are still undecided:
#    - pick the undecided tile with the FEWEST shapes left (fewer branches, and a wrong
#      guess shows up sooner);
#    - for each possible shape, push a copy of the board with that tile set to it onto a
#      stack (boards are lists of small ints, so copying is cheap);
#    - take a board off the stack and run step 3 on it. If a tile runs out of shapes or a
#      loop that's too small appears, drop it and try the next.
#    On the real input steps 2 and 3 solve the whole board, so no guessing is needed; it is
#    there in case they ever get stuck.
#
# 5. The answer must be unique. The search keeps going after the first solution in case
#    there's a second. The puzzle says to "figure out" the repair, implying exactly one; if
#    we find none, or two, we stop with an error rather than print a score that might be
#    wrong.
#
# 6. Scoring is print_time() from part 1; every tile is known now, so every tile counts.


def certain(possible, t, d):
    """Is it certain that tile t connects in direction d?"""
    return possible[t] & ~HAS[d] == 0


def apply_loop_rule(possible):
    """Apply the loop rule once.

    Returns None for a contradiction, otherwise the tiles that lost shapes (empty if none).
    """
    links = {t: [d for d in DIRECTIONS if certain(possible, t, d)] for t in tiles}
    seen = set()
    changed = []
    # Paths start and end at tiles with exactly one certain connection.
    for end in tiles:
        if len(links[end]) != 1 or end in seen:
            continue
        previous, t, length = None, end, 1
        seen.add(end)
        while True:
            step = [neighbours[t][d] for d in links[t] if neighbours[t][d] != previous]
            if not step:
                break
            previous, t = t, step[0]
            seen.add(t)
            length += 1
            if len(links[t]) != 2:
                break
        if length == len(tiles):
            continue  # this path covers everything, so closing it is exactly what we want
        for d in DIRECTIONS:
            if neighbours[end][d] == t:
                if possible[end] & HAS[d]:
                    possible[end] &= ~HAS[d]
                    possible[t] &= ~HAS[OPPOSITE[d]]
                    if not possible[end] or not possible[t]:
                        return None
                    changed += [end, t]
    # Any connected tile not on a path is on a closed loop. That's only fine if the loop
    # is the whole board.
    on_loop = next((t for t in tiles if links[t] and t not in seen), None)
    if on_loop is not None:
        previous, t, length = None, on_loop, 0
        while True:
            step = [neighbours[t][d] for d in links[t] if neighbours[t][d] != previous]
            previous, t = t, step[0]
            length += 1
            if t == on_loop:
                break
        if length != len(tiles):
            return None
    return changed


def solve(possible):
    """A list of the one-shape-per-tile boards that make a single loop (at most two, to check
    the answer is unique), or [] if there are none."""
    solutions = []
    stack = [(possible, deque(tiles))]
    while stack and len(solutions) < 2:
        board, queue = stack.pop()
        ok = True
        while queue:
            if not propagate(board, queue):
                ok = False
                break
            changed = apply_loop_rule(board)
            if changed is None:
                ok = False
                break
            # The changed tiles are already narrowed; it's their neighbours that need checking.
            queue = deque({n for t in changed for n in neighbours[t].values() if n is not None})
        if not ok:
            continue
        open_tiles = [t for t in tiles if board[t] & (board[t] - 1)]
        if not open_tiles:
            solutions.append(board)
            continue
        t = min(open_tiles, key=lambda t: board[t].bit_count())
        for name in NAMES:
            if board[t] & BIT[name]:
                guess = board[:]
                guess[t] = BIT[name]
                stack.append((guess, deque([t] + [n for n in neighbours[t].values() if n is not None])))
    return solutions


solutions = solve(start[:])
if len(solutions) != 1:
    sys.exit(f"expected exactly one way to repair the board, found {len(solutions)}")
print("Part 2:", print_time(solutions[0]))
