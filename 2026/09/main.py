import re
import math
import time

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

    # checks whether the neighbouring cells are open, closed, or unknown
    left = get_state(grid, (x - 1, y), 'right')
    right = get_state(grid, (x + 1, y), 'left')
    up = get_state(grid, (x, y - 1), 'down')
    down = get_state(grid, (x, y + 1), 'up')

    # we can place the piece only if 2 sides are open and 2 sides are closed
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

def fill_grid(grid, pieces_to_check=None):
    added_pieces = set()
    if pieces_to_check is None:
        # we put every damaged piece into the set to recheck in the start if we don't specify which pieces to check
        pieces_to_check = {(x, y) for y in range(len(grid)) for x in range(len(grid[y])) if grid[y][x] == '.'}

    while pieces_to_check:
        x, y = pieces_to_check.pop()
        if is_inside(grid, (x, y)) and grid[y][x] == '.':
            grid[y][x] = get_piece(grid, (x, y))
            if grid[y][x] != '.':
                added_pieces.add((x, y))
                pieces_to_check.add((x - 1, y))
                pieces_to_check.add((x + 1, y))
                pieces_to_check.add((x, y - 1))
                pieces_to_check.add((x, y + 1))
    return added_pieces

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

# the two sides each piece connects to
SIDES = {
    '-': ['left', 'right'],
    '|': ['up', 'down'],
    'F': ['right', 'down'],
    '7': ['left', 'down'],
    'L': ['right', 'up'],
    'J': ['left', 'up'],
}

# -------------------- PART 2 --------------------

def get_possible_pieces(grid, position):
    # position is expected to be a '.'
    x, y = position
    states = {
        'left': get_state(grid, (x - 1, y), 'right'),
        'right': get_state(grid, (x + 1, y), 'left'),
        'up': get_state(grid, (x, y - 1), 'down'),
        'down': get_state(grid, (x, y + 1), 'up'),
    }

    # a piece fits if none of its sides is closed
    # and none of the other sides is open
    possible = []
    for piece, sides in SIDES.items():
        if all(states[side] != 'closed' for side in sides) and \
           all(states[side] != 'open' for side in states if side not in sides):
            possible.append(piece)
    return possible

def get_possibilities(grid):
    possible_pieces = {} 

    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] == '.':
                pieces = get_possible_pieces(grid, (x, y))
                possible_pieces[(x, y)] = pieces

    return possible_pieces

MOVES = {'left': (-1, 0), 'right': (1, 0), 'up': (0, -1), 'down': (0, 1)}
OPPOSITE = {'left': 'right', 'right': 'left', 'up': 'down', 'down': 'up'}

def get_circuit_length(grid, start, visited=None):
    # returns None if the circuit cannot be completed from the start position
    # keeps track of visited positions
    position, came_from, length = start, None, 0
    while True:
        if not is_inside(grid, position):
            return None
        x, y = position
        piece = grid[y][x]
        if piece not in SIDES or (came_from and came_from not in SIDES[piece]):
            return None
        if visited is not None:
            visited.add(position)

        direction = next(s for s in SIDES[piece] if s != came_from)
        dx, dy = MOVES[direction]
        position = (x + dx, y + dy)
        came_from = OPPOSITE[direction]
        length += 1
        if position == start:
            return length

def get_full_circuit_length(grid):
    # the final circuit goes through every tile that is not an obstruction
    return sum(c != '#' for row in grid for c in row)

def is_full_circuit(grid):
    # success: one circuit going through every piece on the board
    start = next((x, y) for y, row in enumerate(grid) for x, c in enumerate(row) if c in SIDES)
    return get_circuit_length(grid, start) == get_full_circuit_length(grid)

def copy_grid(grid):
    return [row[:] for row in grid]

def check_pieces_for_small_circuits(grid, added_pieces):
    full_circuit_length = get_full_circuit_length(grid)
    visited = set()
    for added_piece in added_pieces:
        if added_piece not in visited:
            circuit_length = get_circuit_length(grid, added_piece, visited)
            if circuit_length is not None and circuit_length < full_circuit_length:
                return False
    return True

def solve(grid, possibilities):
    if (not possibilities):
        # if there are no more possibilities to fill, check if the grid forms a full circuit (=> success!)
        if is_full_circuit(grid):
            return grid
        return False
    # if there is any . position with no possible pieces, it's a dead end - return False - not succes :(
    if any(len(p) == 0 for p in possibilities.values()):
        return False

    # choose new position with the fewest possible pieces to guess
    piece_to_guess = min(possibilities, key=lambda k: len(possibilities[k]))
    x, y = piece_to_guess
    possible_pieces = possibilities[piece_to_guess]

    # try each possible piece for this position in recursion
    for possible_piece in possible_pieces:
        new_grid = copy_grid(grid)
        new_grid[y][x] = possible_piece
        added_pieces = fill_grid(new_grid, pieces_to_check={(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)})

        # check for any small circuits that cannot be completed in the newly added pieces
        if not check_pieces_for_small_circuits(new_grid, added_pieces | {(x, y)}):
            continue

        result = solve(new_grid, get_possibilities(new_grid))
        if result:
            return result

    return False

with open(filename, 'r') as f:
    part1result = 0
    part2result = 0

    grid = []
    for line in f:
        data = read_line(line.strip())
        grid.append(list(data))

    startT = time.time()
    fill_grid(grid)
    part1result = get_print_time(grid)
    endT = time.time()
    print_grid(grid)

    print('Part 1:', part1result, '(time: %.3fs)' % (endT - startT))

    startT = time.time()
    solved_grid = solve(grid, get_possibilities(grid))
    part2result = get_print_time(solved_grid)
    endT = time.time()
    # print_grid(solved_grid)

    print('Part 2:', part2result, '(time: %.3fs)' % (endT - startT))
