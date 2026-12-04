import re
import math

filename = 'input.txt'

def read_line(line):
    return line

def split_into_columns(barcode, length):
    return [barcode[x::length] for x in range(length)]

def is_single_letter(col):
    col_filtered = list(filter(lambda x: x != '?', col))
    # We check for single letter column or empty column after filtering out '?'
    return len(set(col_filtered)) <= 1

def find_instruction_length(barcode):
    for i in range(1, len(barcode) + 1):
        cols = split_into_columns(barcode, i)
        # Split the barcode into columns of length i 
        # and check if all columns are single-letter columns
        # rgbrg => ['r', 'g', 'b', 'r', 'g'] for 1
        # rgbrg => ['rb', 'gr', 'g'] for 2 
        # rgbrg => ['rr', 'gg', 'b'] for 3 => this is instruction (rgb)

        if all(is_single_letter(column) for column in cols):
            return i

    return len(barcode)

with open(filename, 'r') as f:
    part1result = 0
    part2result = 0

    full_data = ''

    for line in f:
        data = read_line(line.strip())
        part1result += find_instruction_length(data)

        full_data += data

    part2result = find_instruction_length(full_data)

    print('Part 1:', part1result)
    print('Part 2:', part2result)
