import re
import math
import time

filename = 'test.txt'

LINE_PATTERN = re.compile(r'acc = (?:acc|([-]?\d+)) ([\+\-]) (?:acc|([-]?\d+))(?: if acc ([><]) ([-]?\d+))?$')

def read_line(line):
    left_num, op, right_num, cond_op, cond_val = LINE_PATTERN.match(line).groups()
    # only 'acc + X' and 'X - acc' forms are expected
    assert (op == '+') == (left_num is None), f'unexpected form: {line!r}'

    if left_num is None:          
        sign, value = 1, int(right_num) # acc + X
    else:                         
        sign, value = -1, int(left_num) # X - acc

    condition = (cond_op, int(cond_val)) if cond_op is not None else None

    return (sign, value, condition)

def part1(instructions, start_val):
    acc = start_val
    for sign, value, condition in instructions:
        if condition is None or (condition[0] == '>' and acc > condition[1]) or (condition[0] == '<' and acc < condition[1]):
            acc = sign * acc + value
    return acc

with open(filename, 'r') as f:
    part1result = 0
    part2result = 0

    instructions = []
    for line in f:
        if line.strip():
            instructions.append(read_line(line.strip()))

    startT = time.time()
    part1result = part1(instructions, 2026)
    endT = time.time()
    print('Part 1:', part1result, '(time: %.3fs)' % (endT - startT))

    startT = time.time()
    endT = time.time()
    print('Part 2:', part2result, '(time: %.3fs)' % (endT - startT))
