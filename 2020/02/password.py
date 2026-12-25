def validate_password_part_1(password):
    ran, letter, pswd = password
    start, end = tuple(map(int, ran.split('-')))
    counter = 0
    for char in pswd:
        if char == letter[0]:
            counter += 1
    return (counter >= start) and (counter <= end)


def validate_password_part_2(password):
    ran, letter, pswd = password
    start, end = tuple(map(int, ran.split('-')))
    return (pswd[start - 1] == letter[0]) ^ (pswd[end - 1] == letter[0])


passwords = []

with open('input.txt', 'r') as input:
    for line in input:
        passwords.append(tuple(line.split()))

total_part_1 = 0
total_part_2 = 0

for password in passwords:
    if validate_password_part_1(password):
        total_part_1 += 1
    if validate_password_part_2(password):
        total_part_2 += 1

print('part 1:', total_part_1)  # 422
print('part 2:', total_part_2)  # 451
