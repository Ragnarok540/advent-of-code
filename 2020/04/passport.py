passports = []
passport = {}

with open('input.txt', 'r') as input:
    for line in input:
        if line == '\n':
            passports.append(passport)
            passport = {}
            continue
        fields = line.strip().split()
        for field in fields:
            k, v = tuple(field.split(':'))
            passport[k] = v

required_fields = {
    'byr',
    'iyr',
    'eyr',
    'hgt',
    'hcl',
    'ecl',
    'pid'
}

total = 0

for passport in passports:
    if required_fields <= set(passport.keys()):
        total += 1

print('part 1:', total)  # 247
