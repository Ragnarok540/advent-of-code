freqs = {}
# most_common = True
most_common = False

with open('input.txt', 'r') as input:
    for line in input:
        number = int(line)
        try:
            freqs[number] += 1
        except KeyError:
            freqs[number] = 1

sorted_freqs = {
    key: value for key, value in sorted(
        freqs.items(),
        key=lambda item: item[1],
        reverse=most_common
    )
}

counter = 0
result = 1

for key, _ in sorted_freqs.items():
    result *= key
    counter += 1
    if counter == 3:
        break

print(result)

# python3 freqs.py
# most common: 208811148
# least common: 36672000
