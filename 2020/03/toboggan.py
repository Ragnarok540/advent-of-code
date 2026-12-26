def step(area, position, rule):
    rows = len(area)
    cols = len(area[0])
    updated_area = area.copy()
    row, col = position
    right, down = rule
    updated_position = ((row + right) % rows, (col + down) % cols)
    updated_row, updated_col = updated_position
    if updated_area[updated_row][updated_col] == '#':
        updated_area[updated_row][updated_col] = 'X'
    else:
        updated_area[updated_row][updated_col] = 'O'
    return updated_area, updated_position


def count_trees(area):
    counter = 0
    height = len(area)
    width = len(area[0])
    for i in range(height):
        for j in range(width):
            if area[i][j] == 'X':
                counter += 1
    return counter


def print_area(area):
    height = len(area)
    width = len(area[0])
    for i in range(height):
        for j in range(width):
            print(area[i][j], end='')
        print()


def get_input():
    area = []
    with open('input.txt', 'r') as input:
        for line in input:
            area.append(list(line.strip()))
    return area


area = get_input()
position = (0, 0)
rule = (1, 3)
rows = len(area)

for _ in range(rows - 1):
    area, position = step(area, position, rule)

print('part 1:', count_trees(area))  # 223

rules = [(1, 1), (1, 3), (1, 5), (1, 7), (2, 1)]
rows = len(area)
result = 1

for rule in rules:
    down, _ = rule
    position = (0, 0)
    area = get_input()

    for _ in range((rows - 1) // down):
        area, position = step(area, position, rule)

    print_area(area)
    trees = count_trees(area)
    print(trees)
    result *= trees

print('part 2:', result)  # 3517401300
