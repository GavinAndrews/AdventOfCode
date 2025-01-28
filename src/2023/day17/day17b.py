import networkx as nx
from heapq import heappush, heappop

# Define directions: right, down, left, up
DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]


def minimal_heat_loss(grid):
    rows, cols = len(grid), len(grid[0])
    start = (0, 0)
    end = (rows - 1, cols - 1)

    # Priority queue: (total_heat_loss, x, y, direction_index, consecutive_moves)
    pq = [(0, start[0], start[1], -1, 0)]

    # Visited dictionary: key = (x, y, direction_index, consecutive_moves), value = heat_loss
    visited = {}

    while pq:
        heat_loss, x, y, dir_idx, consecutive = heappop(pq)

        # Check if we reached the end
        if (x, y) == end and consecutive >= 4:
            return heat_loss

        # Skip if this state has been visited with a lower or equal heat loss
        if (x, y, dir_idx, consecutive) in visited and visited[(x, y, dir_idx, consecutive)] <= heat_loss:
            continue

        # Mark this state as visited
        visited[(x, y, dir_idx, consecutive)] = heat_loss

        # Explore all possible moves
        for new_dir_idx, (dx, dy) in enumerate(DIRECTIONS):
            nx, ny = x + dx, y + dy

            # Check if the new position is within the grid
            if 0 <= nx < rows and 0 <= ny < cols:
                # Calculate new consecutive moves
                if new_dir_idx == dir_idx:
                    new_consecutive = consecutive + 1
                else:
                    new_consecutive = 1

                # Check movement constraints for ultra crucible
                if new_consecutive > 10:
                    continue  # Cannot move more than 10 blocks in a row
                if dir_idx != -1 and new_dir_idx != dir_idx and consecutive < 4:
                    continue  # Must move at least 4 blocks before turning
                if dir_idx != -1 and (new_dir_idx + 2) % 4 == dir_idx:
                    continue  # Cannot reverse direction

                # Add the new state to the priority queue
                new_heat_loss = heat_loss + grid[nx][ny]
                heappush(pq, (new_heat_loss, nx, ny, new_dir_idx, new_consecutive))

    return -1  # If no path is found


# Step 1: Read the file
with open('input.txt', 'r') as file:
    lines = file.readlines()

# Step 2: Convert each line into a list of integers
grid = []
for line in lines:
    row = [int(char) for char in line.strip()]
    grid.append(row)

# Step 3: Print the grid to verify
for row in grid:
    print(row)

# Compute the minimal heat loss
result = minimal_heat_loss(grid)
print("Minimal heat loss for ultra crucible:", result)