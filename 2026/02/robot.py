def waypoints():
    letters = ['r', 'o', 'y', 'g', 'b', 'v']
    counter = -1

    while True:
        counter += 1
        yield (letters[counter % 6], counter)


def reorder_program(prog):
    freqs = {}
    for letter in prog:
        try:
            freqs[letter] += 1
        except KeyError:
            freqs[letter] = 1

    result = []

    for letter in ['r', 'v', 'b', 'g', 'y', 'o']:
        try:
            value = freqs[letter]
        except KeyError:
            continue
        for _ in range(value):
            result.append(letter)

    return result


program = []

with open('input.txt') as input:
    while True:
        c = input.read(1)
        if not c:
            break
        program.append(c)

program = reorder_program(program)

wp = waypoints()

for letter in program:
    while True:
        l, n = next(wp)
        if l == letter:
            break

if program[0] == 'r':
    print(n + 6)
else:
    print(n)

# python3 robot.py
# n (part 1): 3492
# n (part 2): 5749
