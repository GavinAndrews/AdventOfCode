from setuptools.package_index import local_open

with open('input.txt') as file:
    lines = file.readlines()
    data = ''.join(line.strip() for line in lines).replace('.', '0').replace('#', '1').replace('^', '2')
    int_array = [int(char) for char in data]
    width = len(lines[0].strip())
    height = len(lines)

#print(int_array)
#print(f"Width: {width}, Height: {height}")

position = int_array.index(2)
#print (f"Position: {position}")

row = position // width
col = position % width

#print(f"Row: {row}, Col: {col}")

directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]


def analyse_scenario(obx, oby):

    current_direction = 0
    current_row = row
    current_col = col

    visited = set()
    visited.add((current_row, current_col))
    visited_with_direction = set()
    visited_with_direction.add((current_row, current_col, current_direction))
    loop_detected = False
    while True:
        # print(f"Row: {current_row}, Col: {current_col}")
        new_row = current_row + directions[current_direction][0]
        new_col = current_col + directions[current_direction][1]
        if new_row < 0 or new_row >= height or new_col < 0 or new_col >= width:
            break
        if int_array[new_row * width + new_col] == 1 or (new_row == obx and new_col == oby):
            current_direction = (current_direction + 1) % 4
        else:
            current_row = new_row
            current_col = new_col
            visited.add((current_row, current_col))
        if (current_row, current_col, current_direction) in visited_with_direction:
            loop_detected = True
            break
        else:
            visited_with_direction.add((current_row, current_col, current_direction))

    return len(visited), loop_detected



num_visited, loop_detect = analyse_scenario(None, None)

print(num_visited, loop_detect)

loop_count = 0

for i in range(height):
    for j in range(width):
        num_visited, loop_detect = analyse_scenario(i, j)
        if loop_detect:
            print(num_visited, i, j)
            loop_count += 1

print(loop_count)
