def rng_to_tuple(rng):
    rngs = rng.split(',')
    rng_0 = map(int, rngs[0].split('-'))
    rng_1 = map(int, rngs[1].split('-'))

    return tuple(rng_0), tuple(rng_1)


def overlaps_part_1(rngs):
    a, b = rngs
    a1, a2 = a
    b1, b2 = b
    return (a1 <= b1 and a2 >= b2) or (a1 >= b1 and a2 <= b2)


def overlaps_part_2(rngs):
    a, b = rngs
    a1, a2 = a
    b1, b2 = b
    r_0 = list(range(a1, a2 + 1))
    r_1 = list(range(b1, b2 + 1))
    for r in r_0:
        if r in r_1:
            return True
    return False


ranges = []

with open('input.txt', 'r') as input:
    for line in input:
        ranges.append(line.strip())

total_part_1 = 0
total_part_2 = 0

for rng in ranges:
    rngs = rng_to_tuple(rng)
    if overlaps_part_1(rngs):
        total_part_1 += 1
    if overlaps_part_2(rngs):
        total_part_2 += 1

print('part 1:', total_part_1)  # 453
print('part 2:', total_part_2)  # 919
