import fileinput

# Shapes come first, as blocks "N:" then rows of # and .; then one region
# per line, "WxH: count count ...".
*shape_blocks, region_block = "".join(fileinput.input("input.txt")).strip().split("\n\n")
shapes = [[row for row in block.splitlines()[1:]] for block in shape_blocks]
regions = []
for line in region_block.splitlines():
    size, counts = line.split(":")
    w, h = map(int, size.split("x"))
    regions.append((w, h, list(map(int, counts.split()))))

# Part 1: count the regions that can hold all of their presents (rotating
# and flipping allowed, no overlaps; the . parts of a shape can be used by
# another present).
#
# 1. In general this is a packing puzzle, which is hard: a search over every
#    way to place every present. The example's third region needs that: its
#    presents cover 49 of its 60 cells, yet they can't all be fitted in.
# 2. But two cheap bounds settle most regions without any search:
#    a. Too small: if the presents' # cells add up to more than the region's
#       area, they can't fit, however they're arranged.
#    b. Easily big enough: every shape fits in a 3x3 square. Cut the region
#       into (w // 3) * (h // 3) separate 3x3 squares; if there are at least
#       as many squares as presents, give each present its own square.
# 3. In the real input every region is one or the other (544 fit, 456
#    don't), so the answer comes from arithmetic alone. Only the example
#    reaches the search below; it's kept so the script stays correct on
#    regions the bounds can't decide.
# 4. The search, for regions in between: fill the region cell by cell in
#    reading order. At the first undecided cell, either put a present there
#    (some orientation of some shape still needed, placed so that its own
#    first # cell lands on this cell), or leave the cell empty for good.
#    Every packing is found this way, because the first undecided cell is
#    either covered by some present's first cell or left empty.
# 5. Leaving cells empty is limited: the region has area - (# cells needed)
#    spare cells, its "slack", and each cell left empty uses one up. With
#    little slack that prunes the search hard; the example's third region
#    has 11.
# 6. Keep the region as one integer, a bit per cell, so checking and placing
#    a present are single AND / OR operations on precomputed masks.
# 7. Different orders of placing the same presents often reach the same
#    state, so remember states that failed. Every cell before the first
#    undecided one is decided, so the state is just the bits from there on,
#    the slack left and the counts still to place. Proving the example's
#    third region impossible took about 50 s without this, about 5 s with
#    it. (The real input never gets here, and runs in a fraction of a second.)


def orientations(shape):
    """The distinct rotations and reflections of a shape, each as a list of
    (row, col) offsets from its first # cell in reading order."""
    cells = {(r, c) for r, row in enumerate(shape) for c, ch in enumerate(row) if ch == "#"}
    found = set()
    for _ in range(2):
        for _ in range(4):
            cells = {(c, -r) for r, c in cells}  # rotate a quarter turn
            r0, c0 = min(cells)
            found.add(tuple(sorted((r - r0, c - c0) for r, c in cells)))
        cells = {(r, -c) for r, c in cells}  # flip
    return [list(o) for o in found]


ORIENTATIONS = [orientations(s) for s in shapes]
SIZE = [len(o[0]) for o in ORIENTATIONS]  # # cells per shape


def fits(w, h, counts):
    need = sum(n * s for n, s in zip(counts, SIZE))
    if need > w * h:
        return False  # step 2a
    if sum(counts) <= (w // 3) * (h // 3):
        return True  # step 2b
    # Step 6: the region as one integer, bit y * w + x set when that cell is
    # decided (covered or left empty); each placement is a mask too.
    placements = [[] for _ in range(w * h)]  # per first cell: (shape, mask)
    for s, options in enumerate(ORIENTATIONS):
        for cells in options:
            for y in range(h):
                for x in range(w):
                    spots = [(y + dy, x + dx) for dy, dx in cells]
                    if all(0 <= yy < h and 0 <= xx < w for yy, xx in spots):
                        placements[y * w + x].append((s, sum(1 << (yy * w + xx) for yy, xx in spots)))
    full = (1 << (w * h)) - 1
    counts = counts[:]
    dead = set()  # step 7: states already shown to fail

    def search(filled, slack):  # step 4
        if not any(counts):
            return True
        if filled == full:
            return False
        pos = (~filled & (filled + 1)).bit_length() - 1  # lowest undecided cell
        key = (filled >> pos, pos, slack, tuple(counts))
        if key in dead:
            return False
        for s, m in placements[pos]:
            if counts[s] and not filled & m:
                counts[s] -= 1
                ok = search(filled | m, slack)
                counts[s] += 1
                if ok:
                    return True
        if slack and search(filled | 1 << pos, slack - 1):  # step 5: leave it empty
            return True
        dead.add(key)
        return False

    return search(0, w * h - need)


print("Part 1:", sum(fits(w, h, counts) for w, h, counts in regions))
