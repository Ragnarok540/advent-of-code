def priority_part_1(rucksack):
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


def priority_part_2(group):
    elf_0 = group[0]
    elf_1 = group[1]
    elf_2 = group[2]

    for item in elf_0:
        if item in elf_1 and item in elf_2:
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

total_part_1 = 0

for rucksack in rucksacks:
    total_part_1 += priority_part_1(rucksack)

print('part 1:', total_part_1)  # 7785

total_part_2 = 0

for i in range(0, len(rucksacks), 3):
    group = rucksacks[i:i+3]
    total_part_2 += priority_part_2(group)

print('part 2:', total_part_2)  # 2633
