def window(signal, start, length):
    return signal[start:start + length]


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

length = 3
total = 0
prev_depth = sum(depths[:3])

for i in range(1, len(depths) - length + 1):
    w = window(depths, i, length)
    depth = sum(w)
    if prev_depth < depth:
        total += 1
    prev_depth = depth

print('part 2:', total)  # 1486
