xmas = []

with open('test_input.txt', 'r') as input:
    for line in input:
        xmas.append(list(line.strip()))

with open('input_haskell.txt', 'w') as output:
    for line in xmas:
        output.write(f'{str(line)},\n')
