steps = []

with open('input.txt', 'r') as input:
    for line in input:
        command, value = tuple(line.split())
        steps.append((command, int(value)))

h_pos = 0
v_pos = 0

for step in steps:
    command, value = step
    match command:
        case 'forward':
            h_pos += value
        case 'down':
            v_pos += value
        case 'up':
            v_pos -= value

print('part 1:', h_pos * v_pos)  # 1670340

h_pos = 0
v_pos = 0
aim = 0

for step in steps:
    command, value = step
    match command:
        case 'forward':
            h_pos += value
            v_pos += value * aim
        case 'down':
            aim += value
        case 'up':
            aim -= value

print('part 2:', h_pos * v_pos)  # 1954293920
