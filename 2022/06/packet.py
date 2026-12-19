def window(signal, start, length):
    return signal[start:start + length]


def all_diff(window):
    return len(window) == len(set(window))


signal = ''

with open('input.txt', 'r') as input:
    for line in input:
        signal = line

length = 4

for i in range(0, len(signal) - length):
    w = window(signal, i, length)
    if all_diff(w):
        print('part 1:', i + length)  # 1531
        break

length = 14

for i in range(0, len(signal) - length):
    w = window(signal, i, length)
    if all_diff(w):
        print('part 2:', i + length)  # 2518
        break
