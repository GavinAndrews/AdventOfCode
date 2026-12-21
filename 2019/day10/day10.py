from sightlines import along_an_angle, angle_between, distance_between


class Grid:

    def __init__(self, w, h, elements):
        self.elements = elements
        self.w = w
        self.h = h

    def to_coords(self, index):
        y = int(index / self.w)
        return index - y * self.w, y

    def to_index(self, x, y):
        return y * self.w + x


def build_grid(fname):
    lines = []

    w = -1
    h = 0
    with open(fname) as fp:
        for cnt, line in enumerate(fp):
            s = line.strip()
            w = max(len(s), w)
            if len(s) > 0:
                line = list(map(lambda c: 1 if c == '#' else 0, s))
                lines.append(line)
                h += 1

    flatten = lambda l: [item for sublist in l for item in sublist]

    flat_lines = flatten(lines)

    g = Grid(w, h, flat_lines)
    return g


def part1(file_name):
    g = build_grid(file_name)

    scores = []

    for index0, cell0 in enumerate(g.elements):
        if cell0 != 1:
            scores.append(0)
            continue
        x0, y0 = Grid.to_coords(g, index0)
        score = 0
        for index1, cell1 in enumerate(g.elements):
            if index1 == index0:
                continue
            if cell1 != 1:
                continue
            x1, y1 = Grid.to_coords(g, index1)
            route = along_an_angle(x0, y0, x1, y1)
            # print("From ({0},{1}) to ({2},{3}) : {4}".format(x0, y0, x1, y1, route))
            objects = map(lambda c: g.elements[Grid.to_index(g, c[0], c[1])], route)
            asteroids = list(filter(lambda o: o == 1, objects))
            if len(asteroids) == 1:
                score += 1

        scores.append(score)

    # print(scores)

    best_score = max(scores)
    best_index = scores.index(best_score)
    best_x, best_y = Grid.to_coords(g, best_index)
    # print(best_score)
    # print("Best ({0},{1})".format(best_x, best_y))
    return best_x, best_y, best_score


def part2(file_name, best_x, best_y):
    g = build_grid(file_name)

    angles = []
    distances = []
    kill_order = []
    for index1, cell1 in enumerate(g.elements):
        kill_order.append(None)
        if cell1 != 1:
            angles.append(None)
            distances.append(None)
        else:
            x1, y1 = Grid.to_coords(g, index1)
            angle = angle_between(best_x, best_y, x1, y1)
            # print("From ({0},{1}) to ({2},{3}) : {4}".format(best_x, best_y, x1, y1, angle))
            angles.append(angle)
            distances.append(distance_between(best_x, best_y, x1, y1))

    kill_number = 0
    # Indicate HQ as not killable
    kill_order[g.to_index(best_x, best_y)] = 0

    blasted = []  # the asteroids in the order the laser vaporises them
    current_direction = 0.0
    last_direction = None

    for i in range(0, 1000):

        active_angles = list(filter(lambda a: a[1] is not None and kill_order[a[0]] is None, enumerate(angles)))
        if len(active_angles)==0:
            break

        adjusted_angles_excluding_last_blast = list(filter(lambda a: a[1] != last_direction, active_angles))

        # Synthesise another rotation
        if len(adjusted_angles_excluding_last_blast)==0:
            adjusted_angles_excluding_last_blast = active_angles

        delta_angles = list(map(lambda a: (a[0], a[1] - current_direction), adjusted_angles_excluding_last_blast))
        delta_angles_adjusted_positive = list(map(lambda a: (a[0], (a[1] if a[1] >= 0 else a[1]+360.0)), delta_angles))
        next_intersection = min(map(lambda a: a[1], delta_angles_adjusted_positive))


        dsdsd = list(filter(lambda e: e[1] == next_intersection , delta_angles_adjusted_positive))
        blast_candidates = list(map(lambda e1: (e1[0], distances[e1[0]]), dsdsd))

        nearest = min(map(lambda c: c[1], blast_candidates))
        # print(blast_candidates)
        # print(nearest)
        blast_victim = list(filter(lambda c: c[1] == nearest, blast_candidates))[0]
        # print(blast_victim)

        kill_number += 1
        blast_index = blast_victim[0]
        blast_coords = g.to_coords(blast_index)
        # print("BLAST {0} ({1},{2})".format(kill_number, blast_coords[0], blast_coords[1]))
        blasted.append(blast_coords)

        kill_order[blast_index] = kill_number

        # print(kill_order)
        last_direction = angles[blast_index]

        # print("Last Intersection: {0}".format(last_direction))

        current_direction = last_direction

    return blasted


if __name__ == "__main__":
    assert part1("test5.txt") == (11, 13, 210)
    assert part2("test5.txt", 11, 13)[199] == (8, 2)
    assert part2("test6.txt", 8, 3)[:9] == [(8, 1), (9, 0), (9, 1), (10, 0), (9, 2), (11, 1), (12, 1), (11, 2), (15, 1)]

    x, y, seen = part1("input.txt")
    print(f"Part 1: {seen}, from ({x},{y})")
    x200, y200 = part2("input.txt", x, y)[199]
    print(f"Part 2: {x200 * 100 + y200}")
