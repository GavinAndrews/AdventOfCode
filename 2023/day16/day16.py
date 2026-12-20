# https://adventofcode.com/2023/day/16

from collections import deque


def parse_input(file_path):
    with open(file_path, 'r') as file:
        return [list(line.strip()) for line in file.readlines()]


def simulate_beam(grid, initial_direction='right', initial_position=(0, 0)):
    rows, cols = len(grid), len(grid[0])
    directions = {'right': (0, 1), 'left': (0, -1), 'up': (-1, 0), 'down': (1, 0)}
    mirrors = {
        '/': {'right': 'up', 'left': 'down', 'up': 'right', 'down': 'left'},
        '\\': {'right': 'down', 'left': 'up', 'up': 'left', 'down': 'right'}
    }
    splitters = {
        '|': {'right': ['up', 'down'], 'left': ['up', 'down']},
        '-': {'up': ['left', 'right'], 'down': ['left', 'right']}
    }

    energized = set()
    visited = set()

    queue = deque()
    queue.append((initial_position, initial_direction))

    while queue:
        (x, y), direction = queue.popleft()

        if x < 0 or x >= rows or y < 0 or y >= cols:
            continue

        if ((x, y), direction) in visited:
            continue

        visited.add(((x, y), direction))
        energized.add((x, y))

        cell = grid[x][y]

        if cell == '.':
            dx, dy = directions[direction]
            queue.append(((x + dx, y + dy), direction))
        elif cell in mirrors:
            new_direction = mirrors[cell][direction]
            dx, dy = directions[new_direction]
            queue.append(((x + dx, y + dy), new_direction))
        elif cell in splitters:
            if direction in splitters[cell]:
                for new_direction in splitters[cell][direction]:
                    dx, dy = directions[new_direction]
                    queue.append(((x + dx, y + dy), new_direction))
            else:
                dx, dy = directions[direction]
                queue.append(((x + dx, y + dy), direction))

    return len(energized)


# Example usage:
file_path = 'input.txt'  # Replace with the path to your input file
grid = parse_input(file_path)
print(simulate_beam(grid))  # Output: Number of energized tiles

rows, cols = len(grid), len(grid[0])

max_tiles = None
for i in range(rows):
    energised = simulate_beam(grid, initial_direction='right', initial_position=(i, 0) )
    if max_tiles is None or energised > max_tiles:
        max_tiles = energised

for i in range(rows):
    energised = simulate_beam(grid, initial_direction='left', initial_position=(i, cols-1) )
    if max_tiles is None or energised > max_tiles:
        max_tiles = energised

for i in range(cols):
    energised = simulate_beam(grid, initial_direction='down', initial_position=(0, i) )
    if max_tiles is None or energised > max_tiles:
        max_tiles = energised

for i in range(cols):
    energised = simulate_beam(grid, initial_direction='up', initial_position=(rows-1, i) )
    if max_tiles is None or energised > max_tiles:
        max_tiles = energised

print(max_tiles)