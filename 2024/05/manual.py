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


def sort_update(rules, update):
    if valid_update(rules, update):
        return update

    for rule in rules:
        a, b = rule
        if a not in update or b not in update:
            continue
        idx_a = update.index(a)
        idx_b = update.index(b)
        if idx_a > idx_b:
            up = update.copy()
            up[idx_a] = update[idx_b]
            up[idx_b] = update[idx_a]
            return sort_update(rules, up)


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
total_part_2 = 0

for update in updates:
    if valid_update(rules, update):
        total_part_1 += update[len(update) // 2]
    else:
        up = sort_update(rules, update)
        total_part_2 += up[len(up) // 2]

print('total part 1:', total_part_1)  # 5639
print('total part 2:', total_part_2)  # 5273
