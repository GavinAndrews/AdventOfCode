elements = []

def parse_file(fname):
    global elements, width, height
    elements = []
    with open(fname) as fp:
        for cnt, line in enumerate(fp):
            line = line.strip()
            elements.append((line[0], int(line[1:])))




EAST = (1,0)
WEST = (-1,0)
NORTH = (0,-1)
SOUTH = (0,1)

def adjust_direction(current_direction, rotation_angle):
    if current_direction == NORTH:
        angle = 0
    elif current_direction == EAST:
        angle = 90
    elif current_direction == SOUTH:
        angle = 180
    else: # WEST
        angle = 270
    angle += rotation_angle
    if angle<0:
        angle += 360
    angle = angle % 360
    if angle == 0:
        return NORTH
    elif angle == 90:
        return EAST
    elif angle == 180:
        return SOUTH
    else:
        return WEST




def part1():
    loc_x = 0
    loc_y = 0
    current_direction = EAST

    #print(f"DIR: {current_direction} X: {loc_x} Y: {loc_y}")

    for e in elements:
        if e[0] == "L":
            current_direction = adjust_direction(current_direction, -e[1])
        elif e[0] == "R":
            current_direction = adjust_direction(current_direction, e[1])
        elif e[0] == "N":
            loc_x = loc_x + NORTH[0]*e[1]
            loc_y = loc_y + NORTH[1]*e[1]
        elif e[0] == "E":
            loc_x = loc_x + EAST[0]*e[1]
            loc_y = loc_y + EAST[1]*e[1]
        elif e[0] == "S":
            loc_x = loc_x + SOUTH[0]*e[1]
            loc_y = loc_y + SOUTH[1]*e[1]
        elif e[0] == "W":
            loc_x = loc_x + WEST[0]*e[1]
            loc_y = loc_y + WEST[1]*e[1]
        elif e[0] == "F":
            loc_x = loc_x + current_direction[0]*e[1]
            loc_y = loc_y + current_direction[1]*e[1]

        #print(f"DIR: {current_direction} X: {loc_x} Y: {loc_y}")

    print(f"d: {abs(loc_x)+abs(loc_y)}")


def adjust_wpt(wpt_x, wpt_y, rotation):
    if rotation<0:
        rotation += 360
    rotation %= 360
    if rotation == 0:
        return wpt_x, wpt_y
    elif rotation == 90:
        return -wpt_y, wpt_x
    elif rotation == 180:
        return -wpt_x, -wpt_y
    else: # rotation == 270:
        return wpt_y, -wpt_x


def part2():
    loc_x = 0
    loc_y = 0
    wpt_x = 10
    wpt_y = -1

    #print(f"Initial X: {loc_x} Y: {loc_y} WX: {wpt_x} WY: {wpt_y}")

    for e in elements:
        if e[0] == "L":
            wpt_x, wpt_y = adjust_wpt(wpt_x, wpt_y, -e[1])
        elif e[0] == "R":
            wpt_x, wpt_y = adjust_wpt(wpt_x, wpt_y, e[1])
        elif e[0] == "N":
            wpt_x = wpt_x + NORTH[0]*e[1]
            wpt_y = wpt_y + NORTH[1]*e[1]
        elif e[0] == "E":
            wpt_x = wpt_x + EAST[0]*e[1]
            wpt_y = wpt_y + EAST[1]*e[1]
        elif e[0] == "S":
            wpt_x = wpt_x + SOUTH[0]*e[1]
            wpt_y = wpt_y + SOUTH[1]*e[1]
        elif e[0] == "W":
            wpt_x = wpt_x + WEST[0]*e[1]
            wpt_y = wpt_y + WEST[1]*e[1]
        elif e[0] == "F":
            loc_x = loc_x + wpt_x*e[1]
            loc_y = loc_y + wpt_y*e[1]

        #print(f"{e[0]}{e[1]} ->  X: {loc_x} Y: {loc_y} WX: {wpt_x} WY: {wpt_y}")

    print(f"d: {abs(loc_x)+abs(loc_y)}")

#INPUT_FILE = 'example1.txt'
INPUT_FILE = 'input.txt'

parse_file(INPUT_FILE)
part1()
part2()
