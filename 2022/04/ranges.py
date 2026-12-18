def rng_to_tuple(rng):
    rngs = rng.split(',')
    rng_0 = map(int, rngs[0].split('-'))
    rng_1 = map(int, rngs[1].split('-'))

    return tuple(rng_0), tuple(rng_1)


def overlaps(rngs):
    a, b = rngs
    a1, a2 = a
    b1, b2 = b
    return (a1 <= b1 and a2 >= b2) or (a1 >= b1 and a2 <= b2)


ranges = []

with open('input.txt', 'r') as input:
    for line in input:
        ranges.append(line.strip())

total = 0

for rng in ranges:
    rngs = rng_to_tuple(rng)
    if overlaps(rngs):
        total += 1

print('part 1:', total)  # 453
