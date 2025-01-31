from collections import deque

def count_reachable_plots(grid, steps):
    # Find the starting position
    start = None
    for i in range(len(grid)):
        if 'S' in grid[i]:
            start = (i, grid[i].index('S'))
            break
    if not start:
        return 0

    # Initialize BFS
    queue = deque()
    queue.append((start[0], start[1], 0))  # (row, col, step_count)
    visited = set()
    visited.add((start[0], start[1], 0))

    # Directions: north, south, east, west
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    reachable = set()

    while queue:
        row, col, step = queue.popleft()

        if step == steps:
            reachable.add((row, col))
            continue

        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < len(grid) and 0 <= new_col < len(grid[0]):
                if grid[new_row][new_col] != '#' and (new_row, new_col, step + 1) not in visited:
                    visited.add((new_row, new_col, step + 1))
                    queue.append((new_row, new_col, step + 1))

    return len(reachable)

# Read the grid from input.txt
with open('input.txt', 'r') as file:
    grid = [line.strip() for line in file.readlines()]

# Set the number of steps to 64
steps = 64

# Compute and print the result
print(count_reachable_plots(grid, steps))