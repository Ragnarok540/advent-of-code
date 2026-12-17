def priority(rucksack):
    rucksack_1 = rucksack[:len(rucksack) // 2]
    rucksack_2 = rucksack[len(rucksack) // 2:]

    for item in rucksack_1:
        if item in rucksack_2:
            common = item
            break

    if common.isupper():
        return ord(common) - 38
    else:
        return ord(common) - 96


rucksacks = []

with open('input.txt', 'r') as input:
    for line in input:
        rucksacks.append(list(line.strip()))

total = 0

for rucksack in rucksacks:
    total += priority(rucksack)

print('part 1:', total)  # 7785
