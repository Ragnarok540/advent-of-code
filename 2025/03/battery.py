def joltage_part_1(bank):
    maximum_a = max(bank[:-1])
    index_max = bank.index(maximum_a)
    maxmium_b = max(bank[index_max + 1:])
    return maximum_a * 10 + maxmium_b


def joltage_part_2(bank):
    maximum = max(bank[:-12])
    index_max = bank.index(maximum)
    bank = bank[index_max:]

    while True:
        if len(bank) == 12:
            break
        minimum = min(bank)
        bank.remove(minimum)

    result = list(map(str, bank))

    return int(''.join(result))


banks = []

with open('input.txt', 'r') as input:
    for line in input:
        bank = map(int, list(line.strip()))
        banks.append(list(bank))


total_part_1 = 0
total_part_2 = 0

for bank in banks:
    total_part_1 += joltage_part_1(bank)
    total_part_2 += joltage_part_2(bank)


print('total part 1:', total_part_1)  # 17158
print('total part 2:', total_part_2)  #

# print(joltage_part_2([9,8,7,6,5,4,3,2,1,1,1,1,1,1,1]))
# print(joltage_part_2([8,1,1,1,1,1,1,1,1,1,1,1,1,1,9]))
# print(joltage_part_2([2,3,4,2,3,4,2,3,4,2,3,4,2,7,8]))
# print(joltage_part_2([8,1,8,1,8,1,9,1,1,1,1,2,1,1,1]))
