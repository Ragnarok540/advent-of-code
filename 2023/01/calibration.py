import re


def translate(number):
    try:
        return str(int(number))
    except ValueError:
        match number:
            case 'one':
                return '1'
            case 'two':
                return '2'
            case 'three':
                return '3'
            case 'four':
                return '4'
            case 'five':
                return '5'
            case 'six':
                return '6'
            case 'seven':
                return '7'
            case 'eight':
                return '8'
            case 'nine':
                return '9'


values = []

with open('input.txt', 'r') as input:
    for line in input:
        digits = re.findall(r'\d', line)
        values.append(int(f'{digits[0]}{digits[-1]}'))

print('part 1:', sum(values))  # 53194

values = []

with open('test_input.txt', 'r') as input:
    for line in input:
        digits = re.findall(r'one|two|three|four|five|six|seven|eight|nine|\d', line)
        values.append(int(f'{translate(digits[0])}{translate(digits[-1])}'))

print('part 2:', sum(values))  # 281
