import re

def valid_byr(passport):
    byr = int(passport['byr'])
    return byr >= 1920 and byr <= 2002 

def valid_iyr(passport):
    iyr = int(passport['iyr'])
    return iyr >= 2010 and iyr <= 2020 

def valid_eyr(passport):
    eyr = int(passport['eyr'])
    return eyr >= 2020 and eyr <= 2030

def valid_hgt(passport):
    unit = passport['hgt'][-2:]
    hgt = int(passport['hgt'][:-2])
    if unit == 'cm':
        return hgt >= 150 and hgt <= 193
    if unit == 'in':
        return hgt >= 59 and hgt <= 76
    return False

def valid_hcl(passport):
    hcl = re.findall(r'#[0-9a-f]{6}', passport['hcl'])
    return len(hcl) == 1

def valid_ecl(passport):
    return passport['ecl'] in ['amb', 'blu', 'brn', 'gry', 'grn', 'hzl', 'oth']

def valid_pid(passport):
    pid = re.findall(r'^[0-9]{9}$', passport['pid'])
    return len(pid) == 1

def valid_passport(passport):
    return valid_byr(passport) and \
        valid_iyr(passport) and \
        valid_eyr(passport) and \
        valid_hgt(passport) and \
        valid_hcl(passport) and \
        valid_ecl(passport) and \
        valid_pid(passport)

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

total_part_1 = 0
total_part_2 = 0

for passport in passports:
    if required_fields <= set(passport.keys()):
        total_part_1 += 1
        if valid_passport(passport):
            total_part_2 += 1

print('part 1:', total_part_1)  # 247
print('part 2:', total_part_2)  # 145
