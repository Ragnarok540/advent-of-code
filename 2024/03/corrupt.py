import re


def multiply(mult):
    mult = mult[4:][:-1]
    mult = mult.split(',')
    x = int(mult[0])
    y = int(mult[1])
    return x * y


with open('input.txt', 'r') as input:
    for line in input:
        corrupted = line

mults = re.findall(r'mul\(\d*,\d*\)', corrupted)
total_part_1 = 0

for mult in mults:
    total_part_1 += multiply(mult)


print('total_part_1:', total_part_1)  # 180233229

mults = re.findall(r"mul\(\d*,\d*\)|do\(\)|don't\(\)", corrupted)
total_part_2 = 0
status = True

for mult in mults:
    if mult == "don't()":
        status = False
        continue
    if mult == "do()":
        status = True
        continue
    if status:
        total_part_2 += multiply(mult)


print('total_part_2:', total_part_2)  # 95411583
