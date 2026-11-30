import re
import math

filename = 'test.txt'

def read_line(line):
    return line

with open(filename, 'r') as f:
    part1result = 0
    part2result = 0

    for line in f:
        data = read_line(line.strip())

    print('Part 1:', part1result)
    print('Part 2:', part2result)
