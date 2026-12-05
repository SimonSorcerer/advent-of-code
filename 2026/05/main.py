import re
import math

filename = 'input.txt'

def read_line(line):
    return line

def get_operations(data):
    return re.findall(r'\[([^\]]+)\]', data)

def push_button(value, operation):
    result = None

    if len(operation) == 1:
        result = value + operation[0] if int(value) != 0 else operation[0]
    if operation == 'oct':
        result = oct(int(value))[2:]
    if operation == 'bksp':
        result = bksp(value)
    if operation.startswith('*'):
        result = multiply(value, int(operation[1:]))
    if operation.startswith('/'):
        result = str(int(value) // int(operation[1:]))
    if '->' in operation:
        old, new = operation.split('->')
        result = replace(value, old, new)

    if len(result) > 4:
        return value
    return result

def bksp(value):
    return value[:-1] if len(value) > 1 else '0'

def replace(value, old, new):
    return value.replace(old, new)

def multiply(value, factor):
    return str(int(value) * factor)

def get_values(operations, steps = None):
    possible_values = set({'0'})
    new_values = set({'0'})
    step = 0

    while True:
        this_round_values = set()
        for op in operations:
            for value in new_values:
                this_round_values.add(push_button(value, op))
        step += 1
        if this_round_values.issubset(possible_values) or (steps is not None and step > steps):
            break

        # Only keep the new values that were not already in possible_values
        # for the next round
        new_values = this_round_values - possible_values
        possible_values.update(this_round_values)

    return possible_values

with open(filename, 'r') as f:
    part1result = 0
    part2result = 0

    operations = []
    for line in f:
        data = read_line(line.strip())
        operations.extend(get_operations(data))
    
    part1result = sum(int(v) for v in get_values(operations, 3))
    part2result = sum(int(v) for v in get_values(operations))

    print('Part 1:', part1result)
    print('Part 2:', part2result)
