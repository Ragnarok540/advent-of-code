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


def apply_step_part_1(stacks, step):
    stacks_1 = stacks.copy()
    tokens = step.split()
    assert tokens[0] == 'move'
    moves = int(tokens[1])
    assert tokens[2] == 'from'
    source = int(tokens[3]) - 1
    assert tokens[4] == 'to'
    sink = int(tokens[5]) - 1
    for _ in range(moves):
        crate = stacks_1[source].pop()
        stacks_1[sink].append(crate)
    return stacks_1


def apply_step_part_2(stacks, step):
    stacks_2 = stacks.copy()
    tokens = step.split()
    assert tokens[0] == 'move'
    moves = int(tokens[1])
    assert tokens[2] == 'from'
    source = int(tokens[3]) - 1
    assert tokens[4] == 'to'
    sink = int(tokens[5]) - 1
    crates = []
    for _ in range(moves):
        crates.append(stacks_2[source].pop())
    stacks_2[sink].extend(list(reversed(crates)))
    return stacks_2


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
part = 2

if part == 1:
    for step in program:
        stacks = apply_step_part_1(stacks, step)

    print('part 1:', top_crates(stacks))  # BZLVHBWQF

if part == 2:
    for step in program:
        stacks = apply_step_part_2(stacks, step)

    print('part 2:', top_crates(stacks))  # TDGJQTZSL
