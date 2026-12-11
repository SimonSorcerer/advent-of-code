from collections import defaultdict
import re
import math
import time

filename = 'input.txt'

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

# -------------------- PART 2 --------------------

# each condition splits intervals into more intervals based on condition break point
def split_intervals(intervals, condition):
    applicable = [] # intervals where the condition applies
    non_applicable = []

    for low, high, count in intervals:
        pivot = condition[1]
        if pivot >= low and pivot <= high:
            if condition[0] == '>' and pivot < high:
                non_applicable.append((low, pivot, count))
                applicable.append((pivot + 1, high, count))
            elif condition[0] == '<' and pivot > low:
                applicable.append((low, pivot - 1, count))
                non_applicable.append((pivot, high, count))
            else:
                non_applicable.append((low, high, count))
        else:
            if condition[0] == '>' and pivot < low:
                applicable.append((low, high, count))
            elif condition[0] == '<' and pivot > high:
                applicable.append((low, high, count))
            else:
                non_applicable.append((low, high, count))
    return applicable, non_applicable

def consolidate_intervals(intervals):
    events = defaultdict(int)

    # sweeping intervals to consolidate overlapping ones
    for low, high, count in intervals:
        events[low] += count        
        events[high + 1] -= count 
    
    consolidated = []
    active_count = 0
    last_low = None
    for low in sorted(events):
        if last_low is not None and active_count > 0:
            consolidated.append((last_low, low - 1, active_count))
        active_count += events[low]
        last_low = low
    return consolidated

def apply_operation(intervals, sign, value):
    new_intervals = []
    for low, high, count in intervals:
        if sign == 1:
            new_intervals.append((low + value, high + value, count))
        else:
            new_intervals.append((sign * high + value, sign * low + value, count))
    return new_intervals

def part2(instructions, end_val):
    # check test2.txt for small example of expected behavior for algo
    # this is how I got to understand how to get to the result
    intervals=[(-math.inf, math.inf, 1)]

    for sign, value, condition in instructions:
        if condition is not None:
            applicable, non_applicable = split_intervals(intervals, condition)
            new_intervals = apply_operation(applicable, sign, value)
            intervals = consolidate_intervals(new_intervals + non_applicable)
        else:
            intervals = apply_operation(intervals, sign, value)
            intervals = consolidate_intervals(intervals)

    for low, high, count in intervals:
        if low <= end_val <= high:
            return count
    return 0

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
    part2result = part2(instructions, 2026)
    endT = time.time()
    print('Part 2:', part2result, '(time: %.3fs)' % (endT - startT))
