from collections import deque
import re
import math
import time

filename = 'input.txt'

ROBOT = '@'
SHELTER = 'S'
CRYSTAL = '#'
PATH = '.'

def parse_region(block):
    grid = [list(line) for line in block.strip().split('\n')]
    robots = []
    shelters = []
    for y, row in enumerate(grid):
        for x, c in enumerate(row):
            if c == ROBOT:
                robots.append((x, y))
            elif c == SHELTER:
                shelters.append((x, y))
    return {'grid': grid, 'robots': robots, 'shelters': shelters}

def parse_input(text):
    return [parse_region(block) for block in text.strip().split('\n\n')]

COLORS = {
    ROBOT: '\033[1;93m',   # bold yellow
    SHELTER: '\033[1;92m', # bold green
    CRYSTAL: '\033[38;5;125m',  # dark pink
    PATH: '\033[90m',      # dark gray
}
RESET = '\033[0m'

def print_grid(grid):
    for row in grid:
        print(''.join(COLORS.get(c, '') + c + RESET for c in row))

def get_neighbors(grid, node):
    x, y = node
    neighbors = []
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nx, ny = x + dx, y + dy
        if 0 <= ny < len(grid) and 0 <= nx < len(grid[0]) and grid[ny][nx] != CRYSTAL:
            neighbors.append((nx, ny, grid[ny][nx]))
    return neighbors

def bfs(grid, start):
    visited = set({start})
    queue = deque([(start, 0)])

    while queue:
        node, distance = queue.popleft()

        neighbors = get_neighbors(grid, node)
        for neighbor in neighbors:
            nx, ny, cell = neighbor
            if (nx, ny) not in visited:
                queue.append(((nx, ny), distance + 1))
                visited.add((nx, ny))
            if cell == SHELTER:
                return distance + 1

    return -1

def part1(regions):
    result = 1

    for region in regions:
        print_grid(region['grid'])

        robot_moves = 0
        for robot in region['robots']:
            distance = bfs(region['grid'], robot)
            if distance != -1:
                robot_moves += distance
        
        print(f'Total robot moves for this region: {robot_moves}')
        result *= robot_moves

    return result

with open(filename, 'r') as f:
    part1result = 1
    part2result = 0

    regions = parse_input(f.read())
    
    startT = time.time()
    part1result = part1(regions)
    endT = time.time()

    print('Part 1:', part1result, '(time: %.3fs)' % (endT - startT))
    print('Part 2:', part2result)
