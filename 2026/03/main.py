from itertools import combinations

filename = 'input.txt'

TREE = '#'
GROUND = '.'

def read_line(line):
    return line

def part1(data):
    result = 0

    for i in range(len(data) - 1):
        trees = [x for x, c in enumerate(data[i]) if c == TREE]

        candidates = combinations(trees, 2)

        for candidate in candidates:
            a, b = candidate
            size = b - a
            if i + size < len(data) and data[i + size][a] == TREE and data[i + size][b] == TREE:
                result += 1
        
    return result

def part2(data):
    result = 0
    data_size = len(data)

    trees = []
    for i in range(data_size):
        row_trees = [(i, x) for x, c in enumerate(data[i]) if c == TREE]
        trees += row_trees

    
    for a, b in combinations(trees, 2):
        (x1, y1), (x2, y2) = a, b
        dx = x2 - x1
        dy = y2 - y1
        c = (x1 - dy, y1 + dx)
        d = (x2 - dy, y2 + dx)

        if 0 <= c[0] < data_size and 0 <= c[1] < len(data[0]) and 0 <= d[0] < data_size and 0 <= d[1] < len(data[0]):
            if data[c[0]][c[1]] == TREE and data[d[0]][d[1]] == TREE:
                result += 1

    # Each square is counted twice, so divide by 2
    return result // 2


with open(filename, 'r') as f:
    part1result = 0
    part2result = 0
    data = []

    for line in f:
        data.append(read_line(line.strip()))

    part1result = part1(data)
    part2result = part2(data)

    print('Part 1:', part1result)
    print('Part 2:', part2result)
