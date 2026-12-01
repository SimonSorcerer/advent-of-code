import re
import math

filename = 'input.txt'

def read_line(line):
    code = int(line)
    return code

def part1(sorted_codes):
    return sorted_codes[0][0] * sorted_codes[1][0] * sorted_codes[2][0]

def part2(sorted_codes):
    return sorted_codes[-1][0] * sorted_codes[-2][0] * sorted_codes[-3][0]

with open(filename, 'r') as f:
    part1result = 0
    part2result = 0
    codes = {}

    for line in f:
        code = read_line(line.strip())
        codes[code] = codes.get(code, 0) + 1

    sorted_codes = sorted(codes.items(), key=lambda x: x[1], reverse=True)
    part1result = part1(sorted_codes)
    part2result = part2(sorted_codes)

    print('Part 1:', part1result)
    print('Part 2:', part2result)
