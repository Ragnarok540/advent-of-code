from enum import auto, Enum


class Direction(Enum):
    NORTH = auto()
    EAST = auto()
    SOUTH = auto()
    WEST = auto()

    @classmethod
    def next(cls, direction):
        match direction:
            case cls.NORTH:
                return cls.EAST
            case cls.EAST:
                return cls.SOUTH
            case cls.SOUTH:
                return cls.WEST
            case cls.WEST:
                return cls.NORTH

    @classmethod
    def symbol(cls, direction):
        match direction:
            case cls.NORTH:
                return '^'
            case cls.EAST:
                return '>'
            case cls.SOUTH:
                return 'v'
            case cls.WEST:
                return '<'


def find_guard(area):
    height = len(area)
    width = len(area[0])
    for i in range(height):
        for j in range(width):
            match area[i][j]:
                case '^':
                    return Direction.NORTH, i, j
                case '>':
                    return Direction.EAST, i, j
                case 'v':
                    return Direction.SOUTH, i, j
                case '<':
                    return Direction.WEST, i, j


def guard_step(area):
    direction, i, j = find_guard(area)

    match direction:
        case Direction.NORTH:
            next_step = (i - 1, j)
        case Direction.EAST:
            next_step = (i, j + 1)
        case Direction.SOUTH:
            next_step = (i + 1, j)
        case Direction.WEST:
            next_step = (i, j - 1)

    x, y = next_step
    height = len(area)
    width = len(area[0])

    if any([x < 0, x > height - 1, y < 0, y > width - 1]):
        area[i][j] = 'X'
        return 'end'

    if area[x][y] == '#':
        next_dir = Direction.next(direction)
        area[i][j] = Direction.symbol(next_dir)
        return next_dir, i, j

    area[i][j] = 'X'
    area[x][y] = Direction.symbol(direction)
    return direction, x, y


def print_area(area):
    height = len(area)
    width = len(area[0])
    for i in range(height):
        for j in range(width):
            print(area[i][j], end='')
        print()


def count_steps(area):
    counter = 0
    height = len(area)
    width = len(area[0])
    for i in range(height):
        for j in range(width):
            if area[i][j] == 'X':
                counter += 1
    return counter


area = []


with open('input.txt', 'r') as input:
    for line in input:
        area.append(list(line.strip()))

while True:
    step = guard_step(area)
    if step == 'end':
        break

print('part 1:', count_steps(area))  # 5145
print_area(area)
