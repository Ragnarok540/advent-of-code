values = []

with open('input.txt', 'r') as input:
    for line in input:
        values.append(line.strip())

bits = len(values[0])
freqs = {}

for value in values:
    for bit in range(bits):
        if value[bit] == '1':
            try:
                freqs[bit] += 1
            except KeyError:
                freqs[bit] = 1

result = ''

for bit in range(bits):
    result += '1' if int(freqs[bit]) > len(values) // 2 else '0'

gamma = int(result, 2)
epsilon = int(result, 2) ^ (2 ** bits - 1)

print('part 1:', gamma * epsilon)  # 2640986
