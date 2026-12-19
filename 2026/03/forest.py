forest = []

# path = 'test1.txt'
# path = 'test2.txt'
# path = 'test3.txt'
path = 'test4.txt'
# path = 'test5.txt'
# path = 'test6.txt'
# path = 'input.txt'

with open(path, 'r') as input:
    for line in input:
        forest.append(list(line.strip()))

print(forest)

height = len(forest)
width = len(forest[0])

trees = []

for i in range(height):
    for j in range(width):
        if forest[i][j] == '#':
            trees.append((i, j))


def square(x, y, trees):
    a, b = x
    c, d = y

    if a != c:
        return False

    delta = d - b

    st = set(trees)
    st = st - {x, y}

    if (delta, b) in st and (delta, d) in st:
        return True

    return False


counter = 0

for i in range(len(trees)):
    for j in range(len(trees)):
        if i == j:
            continue
        if square(trees[i], trees[j], trees):
            print(trees[i], trees[j])
            counter += 1


print(counter)
