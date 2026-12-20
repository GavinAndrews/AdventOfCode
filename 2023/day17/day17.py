import networkx as nx


def minimal_heat_loss(grid):
    rows, cols = len(grid), len(grid[0])
    destination = (rows - 1, cols - 1)

    # Directions: up, right, down, left
    directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]

    # Create a directed graph
    G = nx.DiGraph()

    # Iterate over all possible states
    for row in range(rows):
        for col in range(cols):
            for dir_idx in range(4):  # 0: up, 1: right, 2: down, 3: left
                for consecutive in range(1, 4):  # 1, 2, or 3 consecutive moves
                    # Current state
                    current_state = (row, col, dir_idx, consecutive)

                    # Generate next states
                    for new_dir_idx, (dr, dc) in enumerate(directions):
                        new_row, new_col = row + dr, col + dc

                        # Check if the new position is within the grid
                        if 0 <= new_row < rows and 0 <= new_col < cols:
                            # Check if the move is valid (not reversing direction)
                            if new_dir_idx != (dir_idx + 2) % 4:
                                # Calculate new consecutive moves
                                if new_dir_idx == dir_idx:
                                    new_consecutive = consecutive + 1
                                else:
                                    new_consecutive = 1

                                # Ensure the crucible doesn't move more than 3 times in the same direction
                                if new_consecutive <= 3:
                                    # Add edge with weight equal to the heat loss of the destination block
                                    next_state = (new_row, new_col, new_dir_idx, new_consecutive)
                                    G.add_edge(current_state, next_state, weight=grid[new_row][new_col])

    # Add start and end nodes
    start_state = (0, 0, -1, 0)  # No initial direction
    end_states = [(destination[0], destination[1], dir_idx, consecutive)
                  for dir_idx in range(4) for consecutive in range(1, 4)]

    # Add edges from the start state to all possible initial moves
    for dir_idx, (dr, dc) in enumerate(directions):
        new_row, new_col = 0 + dr, 0 + dc
        if 0 <= new_row < rows and 0 <= new_col < cols:
            next_state = (new_row, new_col, dir_idx, 1)
            G.add_edge(start_state, next_state, weight=grid[new_row][new_col])

    # Find the shortest path from the start state to any end state
    min_heat_loss = float('inf')
    for end_state in end_states:
        if nx.has_path(G, start_state, end_state):
            heat_loss = nx.shortest_path_length(G, start_state, end_state, weight='weight')
            if heat_loss < min_heat_loss:
                min_heat_loss = heat_loss

    return min_heat_loss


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


print(minimal_heat_loss(grid))  # Output the minimal heat loss