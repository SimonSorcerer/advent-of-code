from collections import deque
import heapq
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
    visited = {start}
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

def part1(regions, enable_print=False):
    result = 1

    for region in regions:
        robot_moves = 0
        for robot in region['robots']:
            distance = bfs(region['grid'], robot)
            if distance != -1:
                robot_moves += distance
        
        if enable_print:
            print_grid(region['grid'])
            print(f'Total robot moves for this region: {robot_moves}')
        result *= robot_moves

    return result

# -------------------- PART 2 --------------------
# A* algorithm for part 2

def get_distance_map(grid, start):
    distance_map = { start: 0}
    queue = deque([(start, 0)])

    while queue:
        node, distance = queue.popleft()

        neighbors = get_neighbors(grid, node)
        for neighbor in neighbors:
            nx, ny, _ = neighbor
            if (nx, ny) not in distance_map:
                distance_map[(nx, ny)] = distance + 1
                queue.append(((nx, ny), distance + 1))

    return distance_map

def all_directions():
    return [(-1, 0), (1, 0), (0, -1), (0, 1)]

def get_new_state(grid, state, direction):
    new_positions = []
    for x, y in state:
        dx, dy = direction
        nx, ny = x + dx, y + dy
        if 0 <= ny < len(grid) and 0 <= nx < len(grid[0]) and grid[ny][nx] != CRYSTAL:
            new_positions.append((nx, ny))
        else:
            new_positions.append((x, y))
    return tuple(new_positions)

def get_combined_predicted_distance(distance_maps, state):
    return max(min(m[pos] for m in distance_maps if pos in m) for pos in state)

def is_goal_state(state, goal):
    return all(pos in goal for pos in state)

def a_star(grid, robots, shelters):
    # A* search to find minimal moves for all robots to reach shelters
    # We have a joint state of all robots
    # And we have distance prediction map for each shelter 
    # The priority queue will store tuples of (priority, moves, state)
    # where priority = moves to get to current state + predicted distance to goal
    # The heuristic used is the maximum of the minimum distances from each robot to any shelter
    
    start = tuple(robots)
    goal = set(shelters)
    minimal_costs = {start: 0}
    shelter_distance_maps = [get_distance_map(grid, shelter) for shelter in shelters]

    priority = minimal_costs[start] + get_combined_predicted_distance(shelter_distance_maps, start)
    moves = 0

    queue = [(priority, moves, start)]
    
    while queue:
        priority, moves, state = heapq.heappop(queue)

        if is_goal_state(state, goal):
            return minimal_costs[state]

        if moves > minimal_costs[state]:
            continue

        for dx, dy in all_directions():
            new_state = get_new_state(grid, state, (dx, dy))
            new_moves = moves + 1

            if new_state not in minimal_costs or new_moves < minimal_costs[new_state]:
                new_priority = new_moves + get_combined_predicted_distance(shelter_distance_maps, new_state)
                heapq.heappush(queue, (new_priority, new_moves, new_state))
                minimal_costs[new_state] = new_moves

    return -1

def part2(regions, enable_print=False):
    result = 1
    
    for region in regions:
        moves = a_star(region['grid'], region['robots'], region['shelters'])
        if enable_print:
            print_grid(region['grid'])
            print(f'Total moves for this region: {moves}')
        result *= moves

    return result

with open(filename, 'r') as f:
    part1result = 1
    part2result = 0

    regions = parse_input(f.read())

    enable_print = False
    if 'test' in filename:
        enable_print = True
    
    startT = time.time()
    part1result = part1(regions, enable_print=enable_print)
    endT = time.time()

    startT2 = time.time()
    part2result = part2(regions, enable_print=enable_print)
    endT2 = time.time()


    print('Part 1:', part1result, '(time: %.3fs)' % (endT - startT))
    print('Part 2:', part2result, '(time: %.3fs)' % (endT2 - startT2))
