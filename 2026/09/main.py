import re
import math

filename = 'input.txt'

def read_line(line):
    return line

PIECES = ['-', '|', 'F', '7', 'L', 'J', '#', '.']

def is_inside(grid, position):
    x, y = position  # x = column, y = row
    return 0 <= x < len(grid[0]) and 0 <= y < len(grid)

# pieces that have an opening facing the given direction
CONNECTS = {
    'up': ['|', 'J', 'L'],
    'down': ['|', 'F', '7'],
    'left': ['-', 'J', '7'],
    'right': ['-', 'L', 'F'],
}

def get_state(grid, position, direction):
    if not is_inside(grid, position):
        return 'closed'

    x, y = position
    piece = grid[y][x]

    if piece == '.':
        return 'unknown'
    if piece in CONNECTS[direction]:
        return 'open'
    return 'closed'

def get_piece(grid, position):
    x, y = position
    if not is_inside(grid, position) or grid[y][x] != '.':
        return

    # state of the 4 neighbours, computed once
    # each neighbour must open towards this cell
    left = get_state(grid, (x - 1, y), 'right')
    right = get_state(grid, (x + 1, y), 'left')
    up = get_state(grid, (x, y - 1), 'down')
    down = get_state(grid, (x, y + 1), 'up')

    # the shape is decided only when 2 sides are known to connect,
    # or 2 sides are known not to connect (the other 2 then must)
    states = [left, right, up, down]
    if states.count('open') < 2 and states.count('closed') < 2:
        return '.'

    result = '.'

    for piece in PIECES:
        match piece:
            case '-':
                if left != 'closed' and right != 'closed' and up != 'open' and down != 'open':
                    result = piece
            case '|':
                if up != 'closed' and down != 'closed' and left != 'open' and right != 'open':
                    result = piece
            case 'F':
                if right != 'closed' and down != 'closed' and left != 'open' and up != 'open':
                    result = piece
            case '7':
                if left != 'closed' and down != 'closed' and right != 'open' and up != 'open':
                    result = piece
            case 'L':
                if right != 'closed' and up != 'closed' and left != 'open' and down != 'open':
                    result = piece
            case 'J':
                if left != 'closed' and up != 'closed' and right != 'open' and down != 'open':
                    result = piece

    return result

def fill_grid(grid):
    # we put every damaged piece into the set to recheck in the start
    pieces_to_recheck = {(x, y) for y in range(len(grid)) for x in range(len(grid[y])) if grid[y][x] == '.'}

    while pieces_to_recheck:
        x, y = pieces_to_recheck.pop()
        if is_inside(grid, (x, y)) and grid[y][x] == '.':
            grid[y][x] = get_piece(grid, (x, y))
            if grid[y][x] != '.':
                pieces_to_recheck.add((x - 1, y))
                pieces_to_recheck.add((x + 1, y))
                pieces_to_recheck.add((x, y - 1))
                pieces_to_recheck.add((x, y + 1))

PRINT_TIMES = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

def get_print_time(grid):
    total = 0
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            piece = grid[y][x]
            if piece in PRINT_TIMES: 
                total += PRINT_TIMES[piece] * (1 + y + 1000 * x)
    return total

COLORS = {
    '-': '\033[91m',  # red
    '|': '\033[92m',  # green
    'F': '\033[93m',  # yellow
    '7': '\033[94m',  # blue
    'L': '\033[95m',  # magenta
    'J': '\033[96m',  # cyan
    '#': '\033[1;97m',  # bold white
    '.': '\033[90m',  # gray
}
RESET = '\033[0m'

def print_grid(grid):
    for row in grid:
        print(''.join(COLORS.get(c, '') + c + RESET for c in row))

with open(filename, 'r') as f:
    part1result = 0
    part2result = 0

    grid = []
    for line in f:
        data = read_line(line.strip())
        grid.append(list(data))

    fill_grid(grid)
    print_grid(grid)
    part1result = get_print_time(grid)

    print('Part 1:', part1result)
    print('Part 2:', part2result)
