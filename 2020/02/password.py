def validate_password(password):
    ran, letter, pswd = password
    ran = ran.split('-')
    start, end = tuple(map(int, ran))
    letter = letter[0]
    counter = 0
    for char in pswd:
        if char == letter:
            counter += 1
    return (counter >= start) and (counter <= end)


passwords = []

with open('input.txt', 'r') as input:
    for line in input:
        passwords.append(tuple(line.split()))

total = 0

for password in passwords:
    if validate_password(password):
        total += 1

print('part 1:', total)
