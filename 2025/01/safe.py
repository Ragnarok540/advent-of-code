def part_1(rotations):
    dial = 50
    counter = 0

    for rotation in rotations:
        direction = rotation[:1]
        number = int(rotation[1:])

        if direction == 'L':
            dial = (dial - number) % 100
        if direction == 'R':
            dial = (dial + number) % 100

        if dial == 0:
            counter += 1

    return counter


def part_2(rotations):
    dial = 50
    counter = 0

    for rotation in rotations:
        direction = rotation[:1]
        number = int(rotation[1:])

        if direction == 'L':
            for _ in range(number):
                dial = (dial - 1) % 100
                if dial == 0:
                    counter += 1
        if direction == 'R':
            for _ in range(number):
                dial = (dial + 1) % 100
                if dial == 0:
                    counter += 1

    return counter


rotations = []

with open('input.txt', 'r') as input:
    for line in input:
        rotations.append(line)

# rotations = ['L68',
#              'L30',
#              'R48',
#              'L5',
#              'R60',
#              'L55',
#              'L1',
#              'L99',
#              'R14',
#              'L82']

print('part 1:', part_1(rotations))  # 1031
print('part 2:', part_2(rotations))  # 5831
