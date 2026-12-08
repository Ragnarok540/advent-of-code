list_1 = []
list_2 = []
freqs = {}

with open('input.txt', 'r') as input:
    for line in input:
        list_1.append(int(line[:5]))
        number = int(line[8:])
        list_2.append(number)
        try:
            freqs[number] += 1
        except KeyError:
            freqs[number] = 1


list_1 = sorted(list_1)
list_2 = sorted(list_2)

combined = zip(list_1, list_2)
total_part_1 = 0

for x, y in combined:
    total_part_1 += abs(x - y)

print('total part 1:', total_part_1)  # 2815556

total_part_2 = 0

for num in list_1:
    try:
        total_part_2 += num * freqs[num]
    except KeyError:
        continue

print('total part 2:', total_part_2)  # 23927637
