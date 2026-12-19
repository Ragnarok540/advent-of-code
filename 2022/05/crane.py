def crates_to_matrix(crates):
    stacks = list(map(int, crates[-1].split()))
    stacks = list(map(lambda x: x - 1, stacks))

    matrix = []
    level_counter = len(crates[:-1])

    for level in crates[:-1]:
        for stack in stacks:
            value = level[(stack * 4) + 1]
            if value != ' ':
                matrix.append((stack + 1, level_counter, value))
        level_counter -= 1

    return sorted(matrix)


def matrix_to_stacks(matrix, levels):
    stacks = []

    for _ in range(levels):
        stacks.append([])

    for crate in matrix:
        s, _, v = crate
        stacks[s - 1].append(v)

    return stacks


def apply_step(stacks, step):
    stcks = stacks.copy()
    tokens = step.split()
    assert tokens[0] == 'move'
    moves = int(tokens[1])
    assert tokens[2] == 'from'
    source = int(tokens[3]) - 1
    assert tokens[4] == 'to'
    sink = int(tokens[5]) - 1

    for _ in range(moves):
        crate = stcks[source].pop()
        stcks[sink].append(crate)

    return stcks


def top_crates(stacks):
    result = ''
    for stack in stacks:
        result += stack[-1]
    return result


crates = []
program = []
read_program = False

with open('input.txt', 'r') as input:
    for line in input:
        if line == '\n':
            read_program = True
            continue
        if read_program:
            program.append(line.strip())
        else:
            crates.append(line)

matrix = crates_to_matrix(crates)
stacks = matrix_to_stacks(matrix, len(crates[-1].split()))

for step in program:
    stacks = apply_step(stacks, step)

print(top_crates(stacks))  # BZLVHBWQF
