def part1():
    pass


def part2():
    pass


numbers = list()

width = 0
height = 0
elements = []

AVAILABLE, OCCUPIED, FLOOR = 1, 2, 3


def parse_file(fname):
    global elements, width, height
    elements = []
    with open(fname) as fp:
        for cnt, line in enumerate(fp):
            line = line.strip()
            if len(line) > width:
                width = len(line)
            height = height + 1
            for c in line:
                # print (ord(c))
                if c == "L":
                    v = AVAILABLE
                elif c == ".":
                    v = FLOOR
                else:
                    v = OCCUPIED
                elements.append(v)


# print(f"{width} {height}")
# print(f"{elements}")


def get_x_y(elements, x1, y1):
    return elements[y1 * width + x1]


def as_char(i):
    if i == FLOOR:
        return "."
    elif i == AVAILABLE:
        return "L"
    else:
        return "#"


DIRECTIONS = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]

part_map = {}


def get_neighbours(elements, x1, y1, part):
    if part == 1:
        return DIRECTIONS
    else:
        if (x1, y1) in part_map:
            return part_map[(x1, y1)]
        else:
            neighbours = []
            # Build map for this location
            for dx, dy in DIRECTIONS:
                loc_x = x1
                loc_y = y1
                while True:
                    loc_x = loc_x + dx
                    loc_y = loc_y + dy
                    if loc_x < 0 or loc_x >= width:
                        break
                    if loc_y < 0 or loc_y >= height:
                        break
                    if get_x_y(elements, loc_x, loc_y) != FLOOR:
                        neighbours.append((loc_x - x1, loc_y - y1))
                        break
            part_map[(x1, y1)] = neighbours
            return neighbours


def neigbour_count(elements, x1, y1, part):
    n_full = 0
    n_available = 0
    for dx, dy in get_neighbours(elements, x1, y1, part):
        if dx == 0 and dy == 0:
            continue
        if x1 + dx < 0 or x1 + dx >= width:
            continue
        if y1 + dy < 0 or y1 + dy >= height:
            continue
        c = get_x_y(elements, x1 + dx, y1 + dy)
        if c == OCCUPIED:
            n_full = n_full + 1
        elif c == AVAILABLE:
            n_available = n_available + 1
    return n_full, n_available


def occupied_count(elements):
    n = 0
    for y in range(0, height):
        for x in range(0, width):
            if get_x_y(elements, x, y) == OCCUPIED:
                n = n + 1
    return n


def dump(elements, part):
    for y in range(0, height):
        for x in range(0, width):
            print(as_char(get_x_y(elements, x, y)), end="")
        print()
    print("-----------------")
    for y in range(0, height):
        for x in range(0, width):
            print(neigbour_count(elements, x, y, part)[0], end="")
        print()
    print("-----------------")
    for y in range(0, height):
        for x in range(0, width):
            print(neigbour_count(elements, x, y, part)[1], end="")
        print()


def apply_generation_rules(elements, next_generation, part):
    limit = 4 if part == 1 else 5
    modified = False
    for y in range(0, height):
        for x in range(0, width):
            index = y * width + x
            c = get_x_y(elements, x, y)
            if c == FLOOR:
                continue
            full, available = neigbour_count(elements, x, y, part)
            if c == AVAILABLE and full == 0:
                next_generation[index] = OCCUPIED
                modified = True
            elif c == OCCUPIED and full >= limit:
                next_generation[index] = AVAILABLE
                modified = True
    return modified


def solve(part, grid_elements):
    while True:
        # Calculate Next Generation
        #dump(grid_elements, part)
        next_generation = grid_elements.copy()
        modified = apply_generation_rules(grid_elements, next_generation, part)
        grid_elements = next_generation
        if not modified:
            break
    return grid_elements



#INPUT_FILE = 'example1.txt'
INPUT_FILE = 'input.txt'

parse_file(INPUT_FILE)
final_grid = solve(2, elements.copy())
print(f"{occupied_count(final_grid)}")

