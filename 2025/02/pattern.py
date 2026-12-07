def to_tuple(ran):
    numbers = ran.split('-')
    return int(numbers[0]), int(numbers[1])


def is_invalid_part_1(number):
    str_num = str(number)
    len_num = len(str_num)
    if len_num % 2 != 0:
        return False
    return str_num[:len_num // 2] == str_num[len_num // 2:]


def divisors(n):
    result = []
    for i in reversed(range(1, n + 1)):
        if n % i == 0:
            result.append(i)
    return result


def chop(string, number):
    len_str = len(string)
    result = []
    for i in range(0, len_str, number):
        result.append(string[i:i + number])
    return result


def is_invalid_part_2(number):
    str_num = str(number)
    len_num = len(str_num)
    divs = divisors(len_num)
    divs.remove(len_num)
    for div in divs:
        parts = chop(str_num, div)
        if len(set(parts)) == 1:
            return True
    return False


def get_invalid(ran, fun):
    a, b = ran
    numbers = list(range(a, b + 1))
    result = []
    for number in numbers:
        if fun(number):
            result.append(number)
    return result


with open('input.txt', 'r') as input:
    for line in input:
        ranges = line

ranges = ranges.split(',')
ranges = list(map(to_tuple, ranges))
total_part_1 = 0
total_part_2 = 0

for ran in ranges:
    total_part_1 += sum(get_invalid(ran, is_invalid_part_1))

print('total part 1:', total_part_1)  # 19128774598

for ran in ranges:
    total_part_2 += sum(get_invalid(ran, is_invalid_part_2))

print('total part 2:', total_part_2)  # 21932258645
