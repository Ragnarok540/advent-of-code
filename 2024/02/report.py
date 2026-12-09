def increasing(report, low, high):
    number = report[0]
    for level in report[1:]:
        distance = abs(level - number)
        if level < number or distance < low or distance > high:
            return False
        number = level

    return True


def decreasing(report, low, high):
    number = report[0]
    for level in report[1:]:
        distance = abs(level - number)
        if level > number or distance < low or distance > high:
            return False
        number = level

    return True


def is_safe(report):
    return increasing(report, 1, 3) or decreasing(report, 1, 3)


reports = []

with open('input.txt', 'r') as input:
    for line in input:
        report = line.split()
        report = list(map(int, report))
        reports.append(report)

total_part_1 = 0

for report in reports:
    if is_safe(report):
        total_part_1 += 1

print('total_part_1:', total_part_1)  # 257
