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
            # Use modulo to handle infinite repetition
            mod_row = new_row % len(grid)
            mod_col = new_col % len(grid[0])
            if grid[mod_row][mod_col] != '#' and (new_row, new_col, step + 1) not in visited:
                visited.add((new_row, new_col, step + 1))
                queue.append((new_row, new_col, step + 1))

    return len(reachable)

def extrapolate_reachable_plots(grid, target_steps):
    # Determine the size of the grid
    N = len(grid)

    # Compute the number of reachable plots for a few steps
    steps = [N // 2, N // 2 + N, N // 2 + 2 * N]
    results = [count_reachable_plots(grid, s) for s in steps]

    # Use quadratic extrapolation to find the formula
    # Assume the number of reachable plots follows a quadratic function: f(k) = a*k^2 + b*k + c
    # Solve for a, b, c using the results for k = steps[0], steps[1], steps[2]
    A = [
        [steps[0]**2, steps[0], 1],
        [steps[1]**2, steps[1], 1],
        [steps[2]**2, steps[2], 1]
    ]
    B = results
    # Solve the system of equations: A * [a, b, c] = B
    # Using numpy for simplicity
    import numpy as np
    a, b, c = np.linalg.solve(A, B)

    # Compute the result for the target steps
    k = target_steps
    return int(a * k**2 + b * k + c)

# Read the grid from input.txt
with open('input.txt', 'r') as file:
    grid = [line.strip() for line in file.readlines()]

# Set the number of steps to 26,501,365
target_steps = 26501365

# Compute and print the result
print(extrapolate_reachable_plots(grid, target_steps))