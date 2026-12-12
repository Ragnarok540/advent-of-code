xmas = []

with open('input.txt', 'r') as input:
    for line in input:
        xmas.append(list(line.strip()))


def three_window(matrix, x, y):
    return [
        [matrix[x + 0][y], matrix[x + 0][y + 1], matrix[x + 0][y + 2]],
        [matrix[x + 1][y], matrix[x + 1][y + 1], matrix[x + 1][y + 2]],
        [matrix[x + 2][y], matrix[x + 2][y + 1], matrix[x + 2][y + 2]]
    ]


def x_mas(window):
    diag_1 = f'{window[0][0]}{window[1][1]}{window[2][2]}'
    diag_2 = f'{window[0][2]}{window[1][1]}{window[2][0]}'
    return diag_1 in ['MAS', 'SAM'] and diag_2 in ['MAS', 'SAM']


total = 0

for i in range(len(xmas) - 2):
    for j in range(len(xmas[0]) - 2):
        window = three_window(xmas, i, j)
        if x_mas(window):
            total += 1


print('total part 2:', total)  # 1936
