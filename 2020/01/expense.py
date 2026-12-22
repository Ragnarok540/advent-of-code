values = []

with open('input.txt', 'r') as input:
    for line in input:
        values.append(int(line))

exit = False

for v1 in values:
    for v2 in values:
        if v1 + v2 == 2020:
            print('part 1:', v1 * v2)  # 876459
            exit = True
            break
    if exit:
        break

exit = False

for v1 in values:
    for v2 in values:
        for v3 in values:
            if v1 + v2 + v3 == 2020:
                print('part 2:', v1 * v2 * v3)  # 116168640
                exit = True
                break
        if exit:
            break
    if exit:
        break
