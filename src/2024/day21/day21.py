from collections import deque

# Define the numeric keypad layout
numeric_keypad = [
    ['7', '8', '9'],
    ['4', '5', '6'],
    ['1', '2', '3'],
    [' ', '0', 'A']
]

# Define the directional keypad layout
directional_keypad = [
    [' ', '^', 'A'],
    ['<', 'v', '>']
]

# Define movements for the numeric keypad
numeric_moves = {
    '7': (0, 0), '8': (0, 1), '9': (0, 2),
    '4': (1, 0), '5': (1, 1), '6': (1, 2),
    '1': (2, 0), '2': (2, 1), '3': (2, 2),
    '0': (3, 1), 'A': (3, 2)
}

# Define movements for the directional keypad
directional_moves = {
    '^': (-1, 0), 'v': (1, 0), '<': (0, -1), '>': (0, 1)
}

# Function to find the shortest path on the numeric keypad
def bfs(start, target):
    queue = deque([(start, '')])
    visited = set()
    visited.add(start)

    while queue:
        (x, y), path = queue.popleft()

        if (x, y) == target:
            return path

def convert_to_heights(schematic):
    heights = []
    for col in zip(*schematic):
        height = sum(1 for cell in col if cell == '#')
        heights.append(height)
    return heights

def check_fit(lock_heights, key_heights):
    for lh, kh in zip(lock_heights, key_heights):
        if lh + kh > 5:
            return False
    return True

def count_valid_pairs(locks, keys):
    lock_heights = [convert_to_heights(lock) for lock in locks]
    key_heights = [convert_to_heights(key) for key in keys]
    valid_pairs = 0
    for lock in lock_heights:
        for key in key_heights:
            if check_fit(lock, key):
                valid_pairs += 1
    return valid_pairs

# Read the schematics from the input file
locks, keys = parse_schematics('input.txt')

# Count the number of valid lock/key pairs
valid_pairs = count_valid_pairs(locks, keys)

print(f"Number of valid lock/key pairs: {valid_pairs}")