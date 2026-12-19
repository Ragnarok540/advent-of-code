depths = []

with open('input.txt', 'r') as input:
    for line in input:
        depths.append(int(line))

prev_depth = depths[0]
total = 0

for depth in depths[1:]:
    if prev_depth < depth:
        total += 1
    prev_depth = depth

print('part 1:', total)  # 1446
