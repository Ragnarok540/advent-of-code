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


def dampener(report):
    for i in range(len(report)):
        report_copy = report.copy()
        report_copy.pop(i)
        if is_safe(report_copy):
            return True

    return False


reports = []

with open('input.txt', 'r') as input:
    for line in input:
        report = line.split()
        report = list(map(int, report))
        reports.append(report)

total_part_1 = 0
total_part_2 = 0

for report in reports:
    if is_safe(report):
        total_part_1 += 1
        total_part_2 += 1
    else:
        if dampener(report):
            total_part_2 += 1

print('total_part_1:', total_part_1)  # 257
print('total_part_2:', total_part_2)  # 328
