import re
import math

filename = 'input.txt'

def read_line(line):
    return line

def parse_data(data):
    r1 = r'(\w+) is at (\d+),(\d+)'
    r2 = r'(\w+) is ([+-]\d+),([+-]\d+) from (\w+)'
    r3 = r'(\w+) is between (\w+) and (\w+)'

    m1 = re.match(r1, data)
    if m1:
        return (m1.group(1), int(m1.group(2)), int(m1.group(3)), 'at')
    m2 = re.match(r2, data)
    if m2:
        return (m2.group(1), int(m2.group(2)), int(m2.group(3)), m2.group(4), 'from')
    m3 = re.match(r3, data)
    if m3:
        return (m3.group(1), m3.group(2), m3.group(3), 'between')
    return None

def frog(dx, dy, ref):
    return (ref[0] + dx, ref[1] + dy)
def between(ref1, ref2):
    return ((ref1[0] + ref2[0]) // 2, (ref1[1] + ref2[1]) // 2)

def get_coordinates(node, records):
    # print('Reading node:', node)
    rec = records[node]
    if rec[-1] == 'at':
        return (rec[0], rec[1])
    elif rec[-1] == 'from':
        ref = get_coordinates(rec[2], records)
        return frog(rec[0], rec[1], ref)
    elif rec[-1] == 'between':
        ref1 = get_coordinates(rec[0], records)
        ref2 = get_coordinates(rec[1], records)
        return between(ref1, ref2)

with open(filename, 'r') as f:
    part1result = 0
    part2result = 0

    records = {}
    for line in f:
        data = read_line(line.strip())
        parsed = parse_data(data)
        if parsed:
            key, rest = parsed[0], parsed[1:]
            records[key] = rest

    
    part1result = get_coordinates('SHOVEL', records)
    # part2result = get_coordinates('FDSR', records)

    print('Part 1:', part1result)
    print('Part 2:', part2result)

