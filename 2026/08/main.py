import re
import math

filename = 'input.txt'

def parse_input(text):
    seed = re.search(r'Seed: (\w+)', text).group(1)
    password_start = int(re.search(r'Password start: (\d+)', text).group(1))
    password_length = int(re.search(r'Password length: (\d+)', text).group(1))
    return seed, password_start, password_length

def step(seed, n):
    return seed + seed[n - 1: 2 * n - 1][::-1]

def generate_password(seed, password_start, password_length):
    min_length = password_start + password_length
    n = 1

    while len(seed) < min_length:
        #print(n - 1,' step', 'Len: ',len(seed), 'seed:', seed)
        seed = step(seed, n)
        n += 1
    return seed[password_start - 1:password_start + password_length - 1]

def get_prev_position(seed_length, position):
    offset = position - seed_length
    # we get step in which we wrote to position
    n = (math.isqrt(8 * offset + 1) - 1) // 2 + 1
    idx = offset - (n - 1) * n // 2
    return 2 * (n - 1) - idx    

def generate_password_fast(seed, password_start, password_length):
    password = ''
    for i in range(password_start - 1, password_start + password_length - 1):
        idx = i
        while (idx >= len(seed)):
            idx = get_prev_position(len(seed), idx)
        password += seed[idx]

    return password

with open(filename, 'r') as f:
    part1result = 0
    part2result = 0

    seed, password_start, password_length = parse_input(f.read())

    part1result = generate_password(seed, password_start, password_length)
    part2result = generate_password_fast(seed, password_start + 100000000000000, password_length)

    print('Part 1:', part1result)
    print('Part 2:', part2result)
