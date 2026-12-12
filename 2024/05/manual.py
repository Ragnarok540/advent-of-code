def valid_update(rules, update):
    for rule in rules:
        a, b = rule
        if a not in update or b not in update:
            continue
        idx_a = update.index(a)
        idx_b = update.index(b)
        if idx_a > idx_b:
            return False

    return True


rules = []
updates = []

with open('input.txt', 'r') as input:
    for line in input:
        if '|' in line:
            rule = line.strip().split('|')
            rules.append(tuple(map(int, rule)))
        if ',' in line:
            update = line.strip().split(',')
            updates.append(list(map(int, update)))


total_part_1 = 0

for update in updates:
    if valid_update(rules, update):
        total_part_1 += update[len(update) // 2]

print('total part 1:', total_part_1)  # 5639
