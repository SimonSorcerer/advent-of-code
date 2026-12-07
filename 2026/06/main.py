import re
import math
from collections import deque

filename = 'input.txt'

def read_line(line):
    return line

def create_grid(grid, data):
    m = re.match(r'(\d+)-([\d,]+)', data)
    source = m.group(1)
    targets = m.group(2).split(',')
    if source not in grid:
        grid[source] = set(targets)
    else:
        grid[source].update(targets)
    for target in targets:
        if target not in grid:
            grid[target] = {source}
        else:
            grid[target].add(source)

def peel(grid):
    candidates = list(filter(lambda k: len(grid[k]) < 4, grid))

    for candidate in candidates:
        for connection in grid[candidate]:
            grid[connection].remove(candidate)
        del grid[candidate]

    return grid

def find_middle(grid):
    while len(grid) > 1:
        grid = peel(grid)
    
    return list(grid)[0]

# Part 2: Find the corner nodes and calculate coordinates based on distances
# from two corners

def find_corner(grid):
    candidates = list(filter(lambda k: len(grid[k]) == 2, grid))
    return candidates[0] if candidates else None

def find_second_corner(grid, first_corner, distance_map):
    candidates = list(filter(lambda k: len(grid[k]) == 2 and k != first_corner, grid))
    return min(candidates, key=lambda c: distance_map[c])

def bfs(grid, start):
    distances = { start: 0 }
    queue = deque([(start, 0)])

    while queue:
        node, distance = queue.popleft()

        for neighbor in grid[node]:
            if neighbor not in distances:
                queue.append((neighbor, distance + 1))
                distances[neighbor] = distance + 1

    return distances

def get_coordinates(grid):
    first_corner = find_corner(grid)
    distances_a = bfs(grid, first_corner)

    second_corner = find_second_corner(grid, first_corner, distances_a)
    distances_b = bfs(grid, second_corner)

    # formula to calculate coordinates based on distances from two corners
    # 1. distances_a = row + col
    # 2. distances_b = row + (n - 1 - col)
    # ...
    # col = (distances_a - distances_b + n - 1) // 2
    # row = distances_a - col

    coordinates = {}
    grid_size = math.isqrt(len(grid))
    for node in distances_a:
        if node in distances_b:
            col = (distances_a[node] - distances_b[node] + grid_size - 1) // 2
            coordinates[int(node)] = (distances_a[node] - col, col)

    return coordinates

def rotate_coordinates(coords):
    # Function to rotate coordinates 90 degrees clockwise
    for node, (row, col) in coords.items():
        coords[node] = (col, -row)

def swap_coordinates(coords):
    # traverse coordinates matrix and swap positions across the diagonal
    for node, (row, col) in coords.items():
        coords[node] = (col, row)

def add(coord1, coord2):
    return coord1[0] + coord2[0], coord1[1] + coord2[1]

def compare_coordinates(coordinates):
    # This skips for test input (where 2026 is not present)
    if 2026 not in coordinates:
        return None
    
    REFERENCE = { 1: (47, 30), 2: (29, 59), 3: (56, 35) }   
    ref_coords = { 1: coordinates[1], 2: coordinates[2], 3: coordinates[3], 2026: coordinates[2026] }

    for i in range(8):
        dt = REFERENCE[1][0] - ref_coords[1][0], REFERENCE[1][1] - ref_coords[1][1]

        if REFERENCE[2] == add(ref_coords[2], dt) and REFERENCE[3] == add(ref_coords[3], dt):
            return add(ref_coords[2026], dt)
   
        # Rotate coordinates 90 degrees clockwise for the next iteration
        rotate_coordinates(ref_coords)

        # After 4 rotations, swap coordinates to check mirrored positions
        if i == 3:
            swap_coordinates(ref_coords)

    return None

with open(filename, 'r') as f:
    part1result = 0
    part2result = 0

    grid = {}
    for line in f:
        data = read_line(line.strip())
        create_grid(grid, data)

    coordinates = get_coordinates(grid)

    part1result = find_middle(grid)
    part2result = compare_coordinates(coordinates)

    print('Part 1:', part1result)
    print('Part 2:', part2result)
