from operator import pos
import re
import math

filename = 'input.txt'

def read_line(line):
    return line

DATA = 'roygbv'

def get_distance(c1, c2):
    start = DATA.find(c2)
    end = DATA.find(c1)
    return end - start if end > start else len(DATA) - (start - end)

def part1(instruction):
    result = 0

    for i in range(len(instruction)):
        distance = get_distance(instruction[i], instruction[i - 1] if i >= 1 else 'r')
        result += distance
    return result

def part2(instruction):
    SORT_ORDER = 'rvbgyo'
    sorted_instruction = ''.join(sorted(instruction, key=SORT_ORDER.index))

    # You can optimize this by skipping repeated characters (since the distance is always 6)
    return part1(sorted_instruction)

with open(filename, 'r') as f:
    part1result = 0
    part2result = 0

    for line in f:
        program = read_line(line.strip())

    part1result = part1(program)
    part2result = part2(program)

    print('Part 1:', part1result)
    print('Part 2:', part2result)
