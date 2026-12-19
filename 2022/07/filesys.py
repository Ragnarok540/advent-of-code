class File:
    def __init__(self, name, size):
        self.name = name
        self.size = size


class Directory:
    def __init__(self, name, parent):
        self.name = name
        self.parent = parent
        self.files = []
        self.directories = []

    def size(self):
        result = 0
        for file in self.files:
            result += file.size
        for dir in self.directories:
            result += dir.size()
        return result

    def __str__(self):
        return f'name: {self.name}, size: {self.size()}'


def add_dir(directory, name, parent):
    if directory:
        d = Directory(name, parent)
        directory.directories.append(d)
        return d
    else:
        print('root reached')


def add_file(directory, name, size):
    if directory:
        directory.files.append(File(name, int(size)))
    else:
        print('root reached')


def get_dir(directories, name):
    for directory in directories:
        if directory.name == name:
            return directory


def is_command(ins):
    i = ins.split()
    return i[0] == '$'


def is_file(ins):
    i = ins.split()
    try:
        int(i[0])
    except ValueError:
        return False
    return True


def is_dir(ins):
    i = ins.split()
    return i[0] == 'dir'


fs = []

with open('test_input.txt', 'r') as input:
    for line in input:
        fs.append(line.strip())

# print(fs)

root = Directory('/', None)
directories = []
directories.append(root)
pwd = '/'

for ins in fs:
    # print(ins)
    if is_command(ins):
        i = ins.split()
        command = i[1]
        match command:
            case 'cd':
                if i[2] == '..':
                    d = get_dir(directories, pwd)
                    pwd = d.parent
                    continue
                pwd = i[2]
                continue
            case 'ls':
                continue
    if is_file(ins):
        i = ins.split()
        cd = get_dir(directories, pwd)
        add_file(cd, i[1], i[0])
    if is_dir(ins):
        i = ins.split()
        cd = get_dir(directories, pwd)
        d = add_dir(cd, i[1], pwd)
        directories.append(d)

# print(list(map(str, directories)))
max_size = 100000
total = 0

for directory in directories:
    size = directory.size()
    if size < max_size:
        total += size

print('part 1:', total)  # 95347
