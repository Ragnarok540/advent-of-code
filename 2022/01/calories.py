items = []
accumulator = 0

with open('input.txt', 'r') as input:
    for line in input:
        if line == '\n':
            items.append(accumulator)
            accumulator = 0
        else:
            accumulator += int(line)

print('part 1:', max(items))  # 69836

print('part 2:', sum(sorted(items, reverse=True)[:3]))  # 207968
