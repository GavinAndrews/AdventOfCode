import re

import networkx as nx
from networkx import *

deltas = [(0, -1), (-1, 0), (1, 0), (0, 1)]

lines = []
portal_locations = {}
portal_names = ()
max_cols = 0
max_rows = 0


def get_cell(x, y, inhibit_portal_letters=True):
    if x < 0 or y < 0:
        return " "
    line_ = lines[y]
    c = line_[x] if x < len(line_) else ' '
    if is_portal_letter(c) and inhibit_portal_letters:
        return " "
    else:
        return c


def is_portal(x, y):
    if get_cell(x, y) != '.':
        return False
    s = ""
    for delta in deltas:
        s = s + get_cell(x + delta[0], y + delta[1], inhibit_portal_letters=False)
    s = re.sub(r'[ .#]', '', s)
    return len(s) > 0


def is_outer_portal(col, row):
    mid_col = max_cols / 2
    mid_row = max_rows / 2
    to_left_of_centre = col < mid_col
    to_top_of_centre = row < mid_row

    # Four cases....
    for d in deltas:
        adj_col = col + d[0]
        adj_row = row + d[1]
        if is_portal_letter(get_cell(adj_col, adj_row, inhibit_portal_letters=False)):
            if d[0] == -1:
                return to_left_of_centre
            elif d[0] == 1:
                return not to_left_of_centre
            elif d[1] == -1:
                return to_top_of_centre
            else:
                return not to_top_of_centre

    return False


def is_portal_letter(letter):
    if letter == '#' or letter == '.' or letter == ' ':
        return False
    else:
        return True


def portal_name(x, y):
    if is_portal_letter(get_cell(x, y - 1, inhibit_portal_letters=False)):
        return get_cell(x, y - 2, inhibit_portal_letters=False) \
               + get_cell(x, y - 1, inhibit_portal_letters=False)
    elif is_portal_letter(get_cell(x - 1, y, inhibit_portal_letters=False)):
        return get_cell(x - 2, y, inhibit_portal_letters=False) \
               + get_cell(x - 1, y, inhibit_portal_letters=False)
    elif is_portal_letter(get_cell(x, y + 1, inhibit_portal_letters=False)):
        return get_cell(x + 0, y + 1, inhibit_portal_letters=False) \
               + get_cell(x + 0, y + 2, inhibit_portal_letters=False)
    elif is_portal_letter(get_cell(x + 1, y, inhibit_portal_letters=False)):
        return get_cell(x + 1, y, inhibit_portal_letters=False) \
               + get_cell(x + 2, y, inhibit_portal_letters=False)
    else:
        raise ValueError


def read_maze(filename):
    global max_cols, max_rows, portal_names, portal_locations

    with open(filename) as fp:
        for cnt, line in enumerate(fp):
            line = line.replace('\n', '')
            lines.append(line)
            max_cols = max(max_cols, len(line))
            max_rows = cnt

    for row in range(0, max_rows):
        for col in range(0, max_cols):
            if is_portal(col, row):
                if portal_name(col, row) not in portal_locations:
                    portal_locations[portal_name(col, row)] = [(col, row)]
                else:
                    portal_locations[portal_name(col, row)].append((col, row))

    portal_names = list(portal_locations.keys())
    portal_names.sort()

    for pn in portal_names:
        print(f'{pn} {portal_locations[pn]}')


def part1(fname):
    read_maze(fname)

    # Build Network...
    g = nx.Graph()

    # Nodes
    for row in range(0, max_rows):
        for col in range(0, max_cols):
            c = get_cell(col, row)
            if c == '.':
                if is_portal(col, row):
                    pname = portal_name(col, row)
                    if portal_locations[pname][0][0] == col and portal_locations[pname][0][1] == row:
                        g.add_node((col, row), name=pname.upper())
                    else:
                        g.add_node((col, row), name=pname.lower())
                else:
                    g.add_node((col, row), name="PATH:(" + str(col) + "," + str(row) + ")")

    # Edges
    for row in range(0, max_rows):
        for col in range(0, max_cols):
            here = (col, row)
            c = get_cell(col, row)
            if c == '.':
                for delta in deltas:
                    there = (col + delta[0], row + delta[1])
                    c2 = get_cell(there[0], there[1])
                    if c2 == '.':
                        g.add_edge(here, there)

    # Warp Edges
    for pn in portal_names:
        locations = portal_locations[pn]
        if len(locations) > 1:
            g.add_edge(locations[0], locations[1])

    start = portal_locations["AA"][0]
    finish = portal_locations["ZZ"][0]

    step = 0
    path = nx.shortest_path(g, source=start, target=finish)
    for x, y in path:
        print(f"({step} : {x},{y}) ", end='')
        if is_portal(x, y):
            print(portal_name(x, y), end='')
        print()
        step = step + 1

    # g.add_edge((x, y), (x2, y2))
    # g.add_node((x, y), name=v)

    return step


def part2(fname):
    read_maze(fname)

    for row in range(0, max_rows):
        for col in range(0, max_cols):
            if is_portal(col, row):
                if is_outer_portal(col, row):
                    print("P", end='')
                else:
                    print("p", end='')
            else:
                print(get_cell(col, row), end='')

        print("")

    # Build Network...
    g = nx.Graph()

    for layer in range(0, 30):

        # Nodes
        for row in range(0, max_rows):
            for col in range(0, max_cols):
                c = get_cell(col, row)
                if c == '.':
                    if is_portal(col, row):
                        pname = portal_name(col, row)

                        # At Layer > 0 then AA and ZZ considered as walls
                        if layer > 0 and (pname == "AA" or pname == "ZZ"):
                            continue

                        # Only AA and ZZ operate on top level
                        if layer == 0 and (pname != "AA" and pname != "ZZ") and is_outer_portal(col, row):
                            continue

                        if portal_locations[pname][0][0] == col and portal_locations[pname][0][1] == row:
                            g.add_node((col, row, layer), name=pname.upper())
                        else:
                            g.add_node((col, row, layer), name=pname.lower())
                    else:
                        g.add_node((col, row, layer), name="PATH:(" + str(col) + "," + str(row) + ")")

        # Edges
        for row in range(0, max_rows):
            for col in range(0, max_cols):
                here = (col, row, layer)
                c = get_cell(col, row)
                if c == '.':
                    for delta in deltas:
                        there = (col + delta[0], row + delta[1], layer)
                        c2 = get_cell(there[0], there[1])
                        if c2 == '.':
                            g.add_edge(here, there)

    # Add in all the warps between layers
    layer_count = 30
    for layer in range(0, layer_count):
        # Warp Edges
        for pn in portal_names:
            locations = portal_locations[pn]
            if len(locations) < 2:
                continue
            if is_outer_portal(locations[0][0], locations[0][1]):
                outer = locations[0]
                inner = locations[1]
            else:
                outer = locations[1]
                inner = locations[0]

            # Outer Goes Up
            if layer > 0:
                g.add_edge((outer[0], outer[1], layer), (inner[0], inner[1], layer - 1))
                print(f"Link Up: {portal_name(outer[0], outer[1])},{layer} to {portal_name(outer[0], outer[1])},{layer-1}")

            # Inner goes down
            if layer + 1 < layer_count:
                g.add_edge((inner[0], inner[1], layer), (outer[0], outer[1], layer + 1))
                print(f"Link Down: {portal_name(inner[0], inner[1])},{layer} to {portal_name(inner[0], inner[1])},{layer+1}")

    def inner_of(name):
        pl = portal_locations[name]
        if is_outer_portal(pl[0][0], pl[0][1]):
            return pl[1]
        else:
            return pl[0]

    def outer_of(name):
        pl = portal_locations[name]
        if is_outer_portal(pl[0][0], pl[0][1]):
            return pl[0]
        else:
            return pl[1]

    start_loc = outer_of("AA")
    start = (start_loc[0], start_loc[1], 0)
    finish_loc = outer_of("ZZ")
    finish = (finish_loc[0], finish_loc[1], 0)

    step = 0
    path = nx.shortest_path(g, source=start, target=finish)
    for x, y, z  in path:
        print(f"{step}: {x},{y},{z} ", end='')
        if is_portal(x, y):
            print(portal_name(x, y), end='')
        print()
        step = step + 1

    return 0


if __name__ == '__main__':
    # part1("input.txt")
    #    part1("input.txt")
    print(part2("input.txt"))
#    part2("input.txt")
